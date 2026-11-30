import hashlib
import random
import os
import numpy as np
from PIL import Image
from original_refactored import PLShandler as plsh
from definitions import get_project_root

# File name and path constants.
PLS_TXT_PATH = os.path.join(get_project_root(), "data/pls.txt")
PLS_TXT_ENC_PATH = os.path.join(get_project_root(), "data/pls.txt.enc")
OUTPUT_TXT_PATH = os.path.join(get_project_root(), "data/out.txt")

# Gets real index values of a pixel from its img using its assigned number and the image width.
# Pixel numbers are row-major: number = y * width + x.
def _get_pixel_position(pixel_number, width):
    x = pixel_number % width
    y = pixel_number // width

    return x, y

# Hides bits in each LSB (3 max.) of an RGB pixel.
def _hide_bits_in_pixel(img, pixel_number, bits, width):
    x, y = _get_pixel_position(pixel_number, width)
    rgb = img.getpixel((x, y))
    channel_values = [rgb[0], rgb[1], rgb[2]]

    for i in range(len(bits)):
        channel_values[i] = _change_lsb(channel_values[i], bits[i])

    img.putpixel((x, y), (channel_values[0], channel_values[1], channel_values[2]))

# Changes LSB of a single pixel channel value, i.e., "R" or "G" or "B".
def _change_lsb(channel_value, new_bit: int):
    lsb = channel_value % 2

    # Only changes LSB of channel value if it does not match the new bit.
    if lsb != new_bit:
        # Channel value can not be negative, so add 1 if value is literally 0.
        if channel_value == 0:
            channel_value += 1
        # For all other mismatching values, subtract 1.
        else:
            channel_value -= 1

    return channel_value

# Simply returns the LSB of a channel value number.
def _get_lsb(channel_value):
    return channel_value % 2

# Gets the LSB's from a pixel, as a list of 3 bits (R, G, B).
def _read_bits_from_pixel(img, pixel_number, width):
    x, y = _get_pixel_position(pixel_number, width)
    rgb = img.getpixel((x, y))

    return [_get_lsb(rgb[0]), _get_lsb(rgb[1]), _get_lsb(rgb[2])]

# Turns raw ciphertext bytes into one flat list of bits (MSB first), 8 bits per byte.
def data_list_in_bit(data):
    return np.unpackbits(np.frombuffer(data, dtype=np.uint8)).tolist()

# Creates the pls file: a random, secret order of "num_pixels" distinct pixels.
def pls_gen(num_pixels, input_img_path: str):
    img = Image.open(rf"{input_img_path}")
    width, height = img.size

    if num_pixels > width * height:
        raise ValueError("The input image does not have enough pixels for this message.")

    pixel_locator_sequence = list(range(width * height))
    random.shuffle(pixel_locator_sequence)
    pixel_locator_sequence = pixel_locator_sequence[:num_pixels]

    np.savetxt(PLS_TXT_PATH, pixel_locator_sequence, delimiter = "\t")

    return pixel_locator_sequence

# Performs encryption and encodes the secret message (raw ciphertext bytes) into the image.
def lsb_encoding(encoded_bytes, input_img_path: str, output_img_path: str):
    # Variables.
    img = Image.open(rf"{input_img_path}")
    width = img.size[0]
    data_bits = data_list_in_bit(encoded_bytes)

    # Dense packing: every channel of every PLS pixel carries one bit,
    # so n bytes need ceil(8n / 3) pixels (was 3 pixels per hex character).
    num_pixels = -(-len(data_bits) // 3)

    # Creates PLS text file.
    pls = pls_gen(num_pixels, input_img_path)

    # Encodes the message bits, 3 per pixel, across the image (last pixel may get fewer).
    for i in range(num_pixels):
        bits = data_bits[i * 3:i * 3 + 3]
        _hide_bits_in_pixel(img, pls[i], bits, width)

    # Saves output image file.
    img.save(output_img_path)

    # Gets user input for PLS password and encrypts the PLS file.
    pls_password = input("Insert password for PLS encryption: ")
    key = hashlib.sha256(pls_password.encode()).digest()
    plsh.encrypt_file(key, PLS_TXT_PATH)

# Performs decryption and decodes the secret message (raw ciphertext bytes) from the image.
def lsb_decoding(output_img_path: str):
    # Gets user-created PLS password and decrypts PLS file.
    pls_password = input("Insert password for PLS decryption: ")
    key = hashlib.sha256(pls_password.encode()).digest()
    plsh.decrypt_file(key, PLS_TXT_ENC_PATH, OUTPUT_TXT_PATH)

    # The image size comes from the stego image itself, so the input image is not needed.
    stego_image = Image.open(rf"{output_img_path}")
    width, height = stego_image.size

    try:
        pls = np.atleast_1d(np.genfromtxt(OUTPUT_TXT_PATH, delimiter = "\t"))

        if np.isnan(pls).any() or pls.min() < 0 or pls.max() >= width * height:
            raise ValueError

        pls = pls.astype(np.int64)
    except (UnicodeDecodeError, ValueError):
        # AES-CBC has no integrity check: a wrong password just yields garbage.
        os.remove(OUTPUT_TXT_PATH)
        raise SystemExit("Could not read the PLS: wrong PLS password, or "
                         "pls.txt.enc does not belong to this image.")

    # Removes the decrypted pls output file.
    if os.path.exists(OUTPUT_TXT_PATH):
        os.remove(OUTPUT_TXT_PATH)

    # Reads the LSBs of every channel at each PLS pixel.
    bits = []

    for pixel_number in pls:
        bits.extend(_read_bits_from_pixel(stego_image, int(pixel_number), width))

    # 3 * ceil(8n / 3) is in [8n, 8n + 2], so floor(bits / 8) recovers n exactly.
    num_bytes = len(bits) // 8

    return np.packbits(np.array(bits[:num_bytes * 8], dtype=np.uint8)).tobytes()
