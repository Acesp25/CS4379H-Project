# CS 4379H - Team Project
**Group 5:** Aaron Espinoza, Skylar McCauley, John Mattes

## Getting Started
### Prerequisites
* Python 3.14.8+
* conda
* pip (install via conda)

### Setup
1. Make a new virtual environment: `conda create --name myenv`
 - **Note:** 'myenv' is your desired name for the environment
2. Clone the repository: `git clone https://github.com/Acesp25/CS4379H-Project.git`
3. Activate conda environment and install dependencies:
```bash
conda activate myenv
cd CS4379H-Project
pip install -r requirements.txt
```

## Usage
**Note:** Depending on your operating system, use either "python" (Windows) or "python3" (MacOS / Linux) for the following commands.

1. cd into the project's src dir: `cd CS4379H-Project/src`
2. To run the project as intended, do: `python3 -m cli_tool`
 - **Note:** This is our CLI tool, which allows you to choose which version of the program you wish to use
4. To run a specific variant without the CLI tool: `python3 -m variants.(insert variant name here).main`
 - **Example:** `python3 -m variants.compact_pls.main`
 - **Variant Names:** `compact_pls`, `drop_hex_encode`, `no_pls`

## Results

For the following tables, we reproduced the output images with the following secret message and passwords:

* Message: **This secret message has to be embedded
into the image**

* Message Password: **password**

* PLS Password: **password**

### Table 1: original_refactored

We measured the PSNR value and the `pls.txt.enc` file size produced for each output image by the `original_refactored` program. These reproduced results are used as a baseline to compare with the newer variant programs.

| Image | PSNR | PLS |
| --- | --- | --- |
| in1.png | 73.49 dB | 7976 Bytes |
| in2.png | 78.97 dB | 7976 Bytes |
| in3.png | 80.81 dB | 7976 Bytes |
| in4.png | 79.56 dB | 7976 Bytes |
| in5.png | 80.36 dB | 7976 Bytes |

### Table 2: compact_pls
Since the `compact_pls` variant only adjusts the output pls file, the image itself remains untouched. Values displayed in the table were achieved via the `compare.py` script in `tests/compact_pls/`
| Image | original PLS size | compact_pls size | Shrinkage |
| --- | --- | --- | --- |
| in1.png | 7976 Bytes | 664 Bytes | 12.01x smaller|
| in2.png | 7976 Bytes | 744 Bytes | 10.72x smaller |
| in3.png | 7976 Bytes | 744 Bytes | 10.72x smaller |
| in4.png | 7976 Bytes | 744 Bytes | 10.72x smaller |
| in5.png | 7976 Bytes | 744 Bytes | 10.72x smaller |

### Table 3: drop_hex_encode

| Image | PSNR | Original PLS | PLS without Hex Encoding |
| --- | --- | --- | --- |
| in1.png | 85.17 dB | 488 Bytes | 424 Bytes |
| in2.png | 92.12 dB | 488 Bytes | 424 Bytes |
| in3.png | 92.93 dB | 488 Bytes | 424 Bytes |
| in4.png | 91.85 dB | 488 Bytes | 424 Bytes |
| in5.png | 92.49 dB | 488 Bytes | 424 Bytes |

### Table 4: no_pls

The results in this table show that the images produced from this variant are barely different from those produced by the `original_refactored` program, despite having an additional 4 byte header that results in more LSB's being altered.

| Image | PSNR |
| --- | --- |
| in1.png | 73.44 dB |
| in2.png | 79.08 dB |
| in3.png | 80.74 dB |
| in4.png | 79.38 dB |
| in5.png | 80.28 dB |

## Our Contributions
### General
We refactored the original project to be easier to use when building our different variant programs.

### compact_pls
The 'compact_pls' variant utilizes bit packing to decrease the size of the generated pls file by 10x.
 - To run our test script, do: `python3 -m tests.compact_pls.compare`

### drop_hex_encode
We created a `drop_hex_encode` variant that densely packs the message within pixels while also using UTF-8 for encoding the message rather than hex. This allows a longer message to be used on smaller files as well as providing a very small decrease in RAM usage. A test program to compare memory usages between `drop_hex_encode` and `original_refactored` is also included. Results are printed to the console and can also be outputted to a spreadsheet (`.csv` file).

### no_pls
We created a `no_pls` variant that removes the need for a PLS file. Instead, the sender and receiver can generate the same pixel order sequence using a shared password.

## Additional References
**Foundational Paper:** S. M. Masud Karim, M. S. Rahman and M. I. Hossain, *"A new approach for LSB based image steganography using secret key"*
* [Link to paper](https://ieeexplore.ieee.org/document/6164800)

**Contemporary Paper:** Saralya Roy, Md. Moinul Islam, *"A Hybrid Secured Approach Combining LSB Steganography and AES Using Mosaic Images for Ensuring Data Security"*
* [Link to paper](https://dl.acm.org/doi/10.1007/s42979-022-01046-8)

## Acknowledgements
We built our project on top of the work by **Sahil Gangurde** and **Krishnakant Tiwari**. All credit for the original program goes to them. Here is a link to their original work: [Link to original GitHub repository](https://github.com/lostmartian/LSB-Steganography-using-Pixel-Locator-Sequence-With-AES).
