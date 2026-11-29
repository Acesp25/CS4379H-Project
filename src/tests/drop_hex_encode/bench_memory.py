"""
Reproduce the "hex vs. no hex" memory benchmark

Usage (Linux/macOS):
    python3 bench_memory.py --with-hex   path/to/with_hex/original_refactored \
                            --hex-dropped path/to/hex_dropped/original_refactored
    python3 bench_memory.py ... --quick      # skips the 4 MP, 12 MP, and 24 MP images (those need ~2 GB RAM)

Memory Requirements: 5 GB RAM for the full benchmark, 2 GB RAM for the quick benchmark.
Full benchmark will take ~10 minutes. Quick benchmark will take ~3 minutes. Tested on M1 Pro MacBook Pro with 32GB RAM.

Each case runs in its own fresh Python process, in a throwaway folder, so nothing in your
real project (data/, pls files, output images) is touched. A minimal definitions.py is
written into that folder, so your own definitions.py is not used.

Requires: pillow numpy pyaes pbkdf2 pycryptodomex
These requirements are to be installed in the project's directories, not in this benchmark folder.

Units: "peak" = tracemalloc peak in MB (10^6 bytes) of Python/NumPy allocations;
       "rss growth" = growth of the process's peak resident memory in MiB.
"""
import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile

IMAGES = [("1 KB", 18, 18), ("100 KB", 182, 182), ("1 MB", 700, 512),
          ("4 MP", 2000, 2000), ("12 MP", 4000, 3000), ("24 MP", 6000, 4000)]   # noise PNGs: sizes are approximate file sizes
MESSAGES = [8, 10000]                                      # bytes
DEFINITIONS = "from pathlib import Path\n\n\ndef get_project_root():\n    return str(Path(__file__).parent)\n"


def child(root, image, msglen):
    """Runs ONE encode in this (fresh) process and prints a JSON line."""
    import builtins
    import random
    import resource
    import tracemalloc

    msglen = int(msglen)
    sys.path.insert(0, root)
    os.chdir(root)
    builtins.input = lambda prompt="": "plspw"        # answers the PLS-password prompt
    random.seed(1)
    from original_refactored import AES, LSB

    msg = ("hi there " * (msglen // 9 + 1))[:msglen]
    rss_unit = 1 if sys.platform == "darwin" else 1024  # ru_maxrss is bytes on macOS, KB on Linux
    base = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    tracemalloc.start()
    try:
        ct = AES.encrypt(msg, "pw")
        LSB.lsb_encoding(ct, image, os.path.join(root, "data", "images", "output", "out.png"))
        _, peak = tracemalloc.get_traced_memory()
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        pls_pixels = sum(1 for _ in open(LSB.PLS_TXT_PATH))
        rec = {"status": "ok", "peak_mb": round(peak / 1e6, 2),
               "rss_growth_mib": round((rss - base) * rss_unit / 2**20, 1), "pls_pixels": pls_pixels}
    except (IndexError, ValueError):                   # message needs more pixels than the image has. Message cannot be larger than image itself
        rec = {"status": "does not fit"}
    print(json.dumps(rec))


def run_case(package_dir, image, msglen):
    root = tempfile.mkdtemp(prefix="stego_bench_")
    try:
        shutil.copytree(package_dir, os.path.join(root, "original_refactored"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        with open(os.path.join(root, "definitions.py"), "w") as f:
            f.write(DEFINITIONS)
        os.makedirs(os.path.join(root, "data", "images", "output"))
        out = subprocess.run([sys.executable, os.path.abspath(__file__), "--child", root, image, str(msglen)],
                             capture_output=True, text=True)
        if out.returncode != 0:
            sys.exit(f"Run failed for {package_dir}:\n{out.stderr}")
        return json.loads(out.stdout.strip().splitlines()[-1])
    finally:
        shutil.rmtree(root, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--with-hex", required=True, help="original_refactored folder BEFORE the hex change")
    ap.add_argument("--hex-dropped", required=True, help="original_refactored folder AFTER the hex change")
    ap.add_argument("--quick", action="store_true", help="skip the 4 MP, 12 MP, and 24 MP images")
    ap.add_argument("--csv", default="memory_results.csv",
                    help="where to save the results, or 'none' to skip CSV output")
    args = ap.parse_args()

    import numpy as np
    from PIL import Image

    images = IMAGES[:3] if args.quick else IMAGES
    rng = np.random.default_rng(3)
    rows = []
    header = f"{'image':8} {'msg B':>6} | {'peak with hex':>13} {'peak dropped':>12} {'saved MB':>9} | {'px with hex':>11} {'px dropped':>10}"
    print(header)
    print("-" * len(header))
    with tempfile.TemporaryDirectory(prefix="stego_imgs_") as imgdir:
        for label, w, h in images:
            path = os.path.join(imgdir, f"{label.replace(' ', '')}.png")
            Image.fromarray(rng.integers(0, 256, (h, w, 3), dtype=np.uint8)).save(path)
            for m in MESSAGES:
                a = run_case(args.with_hex, path, m)
                b = run_case(args.hex_dropped, path, m)
                fmt = lambda r, k: f"{r[k]:.2f}" if r["status"] == "ok" else "no fit"
                saved = f"{a['peak_mb'] - b['peak_mb']:.2f}" if a["status"] == b["status"] == "ok" else "n/a"
                px = lambda r: str(r["pls_pixels"]) if r["status"] == "ok" else "no fit"
                print(f"{label:8} {m:>6} | {fmt(a, 'peak_mb'):>13} {fmt(b, 'peak_mb'):>12} {saved:>9} | {px(a):>11} {px(b):>10}")
                rows.append({"image": label, "pixels": w * h, "msg_bytes": m,
                             "with_hex_status": a["status"], "with_hex_peak_mb": a.get("peak_mb"),
                             "with_hex_rss_growth_mib": a.get("rss_growth_mib"), "with_hex_pls_pixels": a.get("pls_pixels"),
                             "hex_dropped_status": b["status"], "hex_dropped_peak_mb": b.get("peak_mb"),
                             "hex_dropped_rss_growth_mib": b.get("rss_growth_mib"), "hex_dropped_pls_pixels": b.get("pls_pixels")})
    if args.csv != "none":
        with open(args.csv, "w", newline="") as f:
            wr = csv.DictWriter(f, fieldnames=list(rows[0]))
            wr.writeheader()
            wr.writerows(rows)
        print(f"\nSaved {args.csv}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--child":
        child(*sys.argv[2:5])
    else:
        main()
