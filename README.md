# CS 4379H - Team Project
**Group 5:** Aaron Espinoza, Skylar McCauley, John Mattes

## Getting Started

### Prerequisites
* conda
* Python 3.14.8+
* pip (install via conda)

### Installation

#### Make a new virt env:

`conda create --name myenv`

* Replace "myenv" with whatever name you want to give to your new conda virtual environment.

#### Clone the repository:

`git clone https://github.com/Acesp25/CS4379H-Project.git`

#### Install dependencies:

`conda activate myenv`

`cd CS4379H-Project`

`pip install -r requirements.txt`

## Usage

* Depending on your operating system, use either "python" (Windows) or "python3" (MacOS / Linux) for the following commands.

### First change directory to "src":

`cd CS4379H-Project/src`

### To run the project as intended:

`python3 -m cli_tool`

### To run *ONLY* the (refactored) original program:

`python3 -m original_refactored`

### To run *ONLY* the compact PLS variant:

`python3 -m compact_pls`

### To run *ONLY* the dropped hex encoding variant:

`python3 -m drop_hex_encode`

### To run *ONLY* the variant without PLS:

`python3 -m no_pls`

### Commands:

* When using the CLI tool, enter `A` to run the original (refactored) program.

* When using the CLI tool, enter `B` to run the *compact PLS* variant.

* When using the CLI tool, enter `C` to run the *no hex encoding* variant.

* When using the CLI tool, enter `D` to run the *no pls* variant.

## Our Contributions

We refactored the original project to be easier to use when building our different variant programs.

TODO: `Add compact_pls` description here.

TODO: `Add drop_hex_encode` description here.

We created a `no_pls` variant that removes the need for a PLS file. Instead, the sender and receiver can generate the same pixel order sequence using a shared password.

## Additional References

**Paper 1: Author names:** Description

* [Link to paper](LINK HERE)

**Paper 2: Author names:** Description

* [Link to paper](LINK HERE)

## Acknowledgements

We built our project on top of the work by **Sahil Gangurde** and **Krishnakant Tiwari**. All credit for the original program goes to them. Here is a link to their original work: [Link to original GitHub repository](https://github.com/lostmartian/LSB-Steganography-using-Pixel-Locator-Sequence-With-AES).
