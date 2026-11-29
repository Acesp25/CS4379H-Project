# Reproduce the “hex vs. no hex” memory benchmark

`bench_memory.py` compares memory use for the `original_refactored` package before and after the hex change. It reports results to the terminal and writes detailed measurements to `memory_results.csv` by default.

## Usage (Linux/macOS)

Run from the benchmark directory, providing both project package directories:

```bash
python3 bench_memory.py --with-hex path/to/with_hex/original_refactored \
						--hex-dropped path/to/hex_dropped/original_refactored
```

For a shorter run, add `--quick`; this skips the 4 MP, 12 MP, and 24 MP images, which need about 2 GB of RAM:

```bash
python3 bench_memory.py --with-hex path/to/with_hex/original_refactored \
						--hex-dropped path/to/hex_dropped/original_refactored --quick
```

Use `--csv path/to/results.csv` to choose a different output file, or `--csv none` to skip CSV output.

## Requirements and runtime

- Python 3 and the packages `pillow`, `numpy`, `pyaes`, `pbkdf2`, and `pycryptodomex`.
- Install these packages in the respective project directories, not in the benchmark folder.
- RAM: 5 GB for the full benchmark or 2 GB for the quick benchmark.
- Approximate runtime: 9 minutes for the full benchmark and 3 minutes for the quick benchmark.

Tested on an M1 Pro MacBook Pro with 32 GB RAM. Runtime and memory use may vary by system.

## Isolation and measurements

Each case runs in a fresh Python process and a temporary copy of the package. The benchmark writes a minimal `definitions.py` in that temporary folder, so the project's own `definitions.py` is not used. Temporary files are removed afterward; the benchmark does not touch the real project's `data/`, PLS files, or output images.

“Peak” is the `tracemalloc` peak in MB (10^6 bytes) of Python/NumPy allocations. “RSS growth” is the increase in the process's peak resident memory, reported in MiB. The CSV includes these measurements and status/pixel counts for each image and message-size case.