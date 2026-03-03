"""
Extract image_5 from the Lottie JSON so you can view/edit it.
Also provides utilities for re-embedding edited images.

Run:
    python3 extract_image.py
"""

import json
import base64
import os

BASE_DIR = os.path.dirname(__file__)
LOTTIE_FILE = os.path.join(BASE_DIR, "Untitled file.json")
OUTPUT_DIR = os.path.join(BASE_DIR, "extracted_images")

os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(LOTTIE_FILE) as f:
    data = json.load(f)


# ── Extract ALL image assets ────────────────────────────────────────────────

for asset in data["assets"]:
    if (
        "p" in asset
        and isinstance(asset["p"], str)
        and asset["p"].startswith("data:image")
    ):
        asset_id = asset["id"]
        w = asset.get("w", "?")
        h = asset.get("h", "?")

        # Strip the "data:image/png;base64," prefix
        header, b64data = asset["p"].split(",", 1)
        img_bytes = base64.b64decode(b64data)

        out_path = os.path.join(OUTPUT_DIR, f"{asset_id}.png")
        with open(out_path, "wb") as img_file:
            img_file.write(img_bytes)

        print(f"✅ Extracted {asset_id}.png  ({w}×{h}, {len(img_bytes):,} bytes)")

print(f"\n📂 All images saved to: {OUTPUT_DIR}/")
print(f"\n🎯 image_5.png is the face contour image you want to edit.")
print(f"   It contains: blush, nose, hair, face outline, hairband — all in one image.")


# ── Helper: Re-embed an edited image back into the JSON ─────────────────────


def re_embed_image(lottie_path, image_id, new_image_path, output_path):
    """
    Replace an image asset in the Lottie JSON with a new edited image.

    Usage:
        re_embed_image("Untitled file.json", "image_5", "edited_face.png", "modified.json")
    """
    with open(lottie_path) as f:
        lottie_data = json.load(f)

    with open(new_image_path, "rb") as img_f:
        img_bytes = img_f.read()

    b64_str = base64.b64encode(img_bytes).decode("utf-8")
    data_uri = f"data:image/png;base64,{b64_str}"

    for asset in lottie_data["assets"]:
        if asset.get("id") == image_id:
            asset["p"] = data_uri
            print(f"✅ Replaced {image_id} with {new_image_path}")
            break
    else:
        print(f"❌ Asset '{image_id}' not found!")
        return

    with open(output_path, "w") as f:
        json.dump(lottie_data, f)
    print(f"✅ Saved to {output_path}")


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("TO RE-EMBED AN EDITED IMAGE, use Python:")
    print("=" * 60)
    print(
        """
from extract_image import re_embed_image

# After editing image_5.png in GIMP/Photoshop:
re_embed_image(
    "Untitled file.json",    # source Lottie
    "image_5",               # asset to replace
    "extracted_images/image_5.png",  # your edited image
    "modified.json"          # output
)
"""
    )
