from pathlib import Path

import cv2
import numpy as np


height = 480
width = 640

# Create a black image: (height, width, channels)
image = np.zeros((height, width, 3), dtype=np.uint8)

# OpenCV uses BGR channel order.
image[:160, :] = [255, 0, 0]
image[160:320, :] = [0, 255, 0]
image[320:, :] = [0, 0, 255]

output_path = Path("outputs/color_test.png")
output_path.parent.mkdir(parents=True, exist_ok=True)

saved = cv2.imwrite(str(output_path), image)

print(f"Shape: {image.shape}")
print(f"Data type: {image.dtype}")
print(f"Total pixels: {height * width:,}")
print(f"Memory: {image.nbytes:,} bytes")
print(f"Top-left BGR pixel: {image[0, 0]}")
print(f"Saved successfully: {saved}")
print(f"Output: {output_path}")