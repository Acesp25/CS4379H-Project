from math import log10, sqrt
import cv2
import numpy as np
from definitions import get_project_root

def PSNR(original, compressed):
    mse = np.mean((original - compressed) ** 2)
    err = np.sum((original.astype("float") - compressed.astype("float")) ** 2)
    err /= float(original.shape[0] * original.shape[1])
    if (mse == 0):
        return 100
    max_pixel = 255.0
    print("MSE ", mse)
    psnr = 20 * log10(max_pixel / sqrt(mse))
    return psnr

def main():
    original = cv2.imread(f"{get_project_root()}/data/images/input/in1.png")
    compressed = cv2.imread(f"{get_project_root()}/data/images/output/out1.png")
    value = PSNR(original, compressed)
    print(f"1st PSNR value is {value} dB")
    original = cv2.imread(f"{get_project_root()}/data/images/input/in2.png")
    compressed = cv2.imread(f"{get_project_root()}/data/images/output/out2.png")
    value = PSNR(original, compressed)
    print(f"2nd PSNR value is {value} dB")
    original = cv2.imread(f"{get_project_root()}/data/images/input/in3.png")
    compressed = cv2.imread(f"{get_project_root()}/data/images/output/out3.png")
    value = PSNR(original, compressed)
    print(f"3rd PSNR value is {value} dB")
    original = cv2.imread(f"{get_project_root()}/data/images/input/in4.png")
    compressed = cv2.imread(f"{get_project_root()}/data/images/output/out4.png")
    value = PSNR(original, compressed)
    print(f"4th PSNR value is {value} dB")
    original = cv2.imread(f"{get_project_root()}/data/images/input/in5.png")
    compressed = cv2.imread(f"{get_project_root()}/data/images/output/out5.png")
    value = PSNR(original, compressed)
    print(f"5th PSNR value is {value} dB")

if __name__ == "__main__":
    main()
