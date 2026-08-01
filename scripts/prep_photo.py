from rembg import remove
from PIL import Image, ImageOps
import cv2
import numpy as np
import os

INPUT_IMAGE = "assets/profile.jpg"
OUTPUT_IMAGE = "assets/source-prepped.png"

# Create output directory if needed
os.makedirs("assets", exist_ok=True)

# Remove background
with open(INPUT_IMAGE, "rb") as f:
    input_bytes = f.read()

output_bytes = remove(input_bytes)

with open("assets/temp.png", "wb") as f:
    f.write(output_bytes)

# Load image
img = Image.open("assets/temp.png").convert("RGBA")

# White background
background = Image.new("RGBA", img.size, (255, 255, 255, 255))
background.paste(img, mask=img)

gray = ImageOps.grayscale(background)

gray_np = np.array(gray)

# Improve local contrast
clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
enhanced = clahe.apply(gray_np)

Image.fromarray(enhanced).save(OUTPUT_IMAGE)

print("Saved:", OUTPUT_IMAGE)