import builtins, os, random
from PIL import Image, ImageChops
from definitions import get_project_root
from original_refactored import LSB as orig_lsb, AES as Cipher
from variants.compact_pls import LSB as comp_lsb

# Setup file paths and outputs
ROOT = get_project_root()
INPUT_DIR = os.path.join(ROOT, "data/images/input")
PRESETS = ["in1.png", "in2.png", "in3.png", "in4.png", "in5.png"]

def choose_input():
    print("Choose an input image:")
    for i, name in enumerate(PRESETS, 1):
        print(f"  {i}) {name}")
    print(f"  {len(PRESETS) + 1}) Enter your own path")

    while True:
        choice = input(f"Selection [1-{len(PRESETS) + 1}]: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(PRESETS):
            path = os.path.join(INPUT_DIR, PRESETS[int(choice) - 1])
        elif choice == str(len(PRESETS) + 1):
            raw = input("Path to image: ").strip().strip('"').strip("'")
            path = os.path.abspath(os.path.expanduser(raw))
        else:
            print("Invalid selection, try again.")
            continue

        if os.path.isfile(path):
            return path
        print(f"File not found: {path}")

IN_IMG = choose_input()
OUT_DIR = os.path.join(ROOT, "src/tests/compact_pls/output")
os.makedirs(OUT_DIR, exist_ok=True)

stem = os.path.splitext(os.path.basename(IN_IMG))[0]
out_orig = os.path.join(OUT_DIR, f"orig_{stem}.png")
out_comp = os.path.join(OUT_DIR, f"compact_{stem}.png")

# Funny message to place in our output image
msg = Cipher.encrypt("This secret message has to be embedded into the image", "msgpassword")

# Same seed, same result
random.seed(1111); orig_lsb.lsb_encoding(msg, IN_IMG, out_orig)
random.seed(1111); comp_lsb.lsb_encoding(msg, IN_IMG, out_comp)

# Ensure both outputs are exactly the same
same = ImageChops.difference(Image.open(out_orig).convert("RGB"),
        Image.open(out_comp).convert("RGB")).getbbox() is None

print("Stego images identical:", same)

orig_size = os.path.getsize(orig_lsb.PLS_TXT_ENC_PATH)
comp_size = os.path.getsize(comp_lsb.PLS_BIN_ENC_PATH)

# Output size comparison
print(f"Original PLS: {orig_size} B | Compact PLS: {comp_size} B | {orig_size / comp_size:.2f}x smaller")
print("Round-trip:", Cipher.decrypt(comp_lsb.lsb_decoding(IN_IMG, out_comp), "msgpassword"))
