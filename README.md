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

## Our Contributions
### General
We refactored the original project to be easier to use when building our different variant programs.

### compact_pls
The 'compact_pls' variant utilizes bit packing to decrease the size of the generated pls file by 10x.
 - To run our test script, do: `python3 -m tests.compact_pls.compare`

### drop_hex_encode
TODO: `Add drop_hex_encode` description here.

### no_pls
We created a `no_pls` variant that removes the need for a PLS file. Instead, the sender and receiver can generate the same pixel order sequence using a shared password.

## Additional References
**Foundational Paper:** S. M. Masud Karim, M. S. Rahman and M. I. Hossain, *"A new approach for LSB based image steganography using secret key"*
* [Link to paper](https://ieeexplore.ieee.org/document/6164800)

**Contemporary Paper:** Saralya Roy, Md. Moinul Islam, *"A Hybrid Secured Approach Combining LSB Steganography and AES Using Mosaic Images for Ensuring Data Security"*
* [Link to paper](https://dl.acm.org/doi/10.1007/s42979-022-01046-8)

## Acknowledgements
We built our project on top of the work by **Sahil Gangurde** and **Krishnakant Tiwari**. All credit for the original program goes to them. Here is a link to their original work: [Link to original GitHub repository](https://github.com/lostmartian/LSB-Steganography-using-Pixel-Locator-Sequence-With-AES).
