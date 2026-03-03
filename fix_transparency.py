# Run this: python3 fix_transparency.py

from PIL import Image
import numpy as np
import os

BASE = os.path.dirname(__file__)
edited = os.path.join(BASE, "extracted_images", "image_5_edited.png")

img = Image.open(edited).convert("RGBA")
pixels = np.array(img)

# Find white or near-white pixels (R > 240, G > 240, B > 240)
# Adjust threshold if needed (lower = more aggressive)
THRESHOLD = 240

is_white = (
    (pixels[:, :, 0] > THRESHOLD) &
    (pixels[:, :, 1] > THRESHOLD) &
    (pixels[:, :, 2] > THRESHOLD)
)

# Make those pixels fully transparent
pixels[is_white, 3] = 0

result = Image.fromarray(pixels)
result.save(edited)

white_count = np.sum(is_white)
total = pixels.shape[0] * pixels.shape[1]
print(f"✅ Made {white_count:,} white pixels transparent ({white_count*100/total:.1f}% of image)")
print(f"   Your drawn lines and non-white content are preserved.")
print(f"   Now run: python3 animate_layers.py")