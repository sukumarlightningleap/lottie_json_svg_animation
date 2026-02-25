# Lottie SVG Viewer & Body Part Analyzer — Streamlit App

Build a Streamlit app that loads a Lottie animation JSON, renders the SVG, identifies character body parts from layers, and displays which properties are animated.

## Analysis Results

The Lottie JSON (`Untitled file.json`) contains a **happy character animation** with:

| Layer # | Name | Type | Body Part | Animated Properties |
|---------|------|------|-----------|-------------------|
| 0 | hand | Image | Right Hand | Position (8 kf), Rotation (6 kf) |
| 1 | thumb | Image | Thumb (on right hand) | None |
| 2 | big face | Image | Blush / Cheek Mark | Position (3 kf), Rotation (3 kf) |
| 3 | star line Outlines 2 | Shape | Star decoration | None |
| 4 | star line Outlines | Shape | Star decoration | None |
| 5 | bag sling | Image | Bag/Strap (accessory) | None |
| 6 | small face | Image | Blush / Cheek Mark | None |
| 7 | body side stroke Outlines | Shape | Body side outline | None |
| 8 | arm stroke Outlines 2 | Shape | Left arm outline | None |
| 9 | arm fill Outlines 2 | Shape | Left arm fill | Rotation (6 kf) |
| 10 | expressions Outlines 4 | Shape | Right eye expression | Scale (2 kf), Rotation (2 kf) |
| 11 | expressions Outlines 3 | Shape | Left eye expression | Scale (2 kf), Rotation (2 kf) |
| 12 | expressions Outlines 2 | Shape | Mouth expression | Scale (3 kf), Rotation (3 kf) |
| 13 | expressions Outlines | Shape | Facial expressions base | None |
| 14 | fc | Image | Face outline/contour | Position (3 kf), Rotation (2 kf) |
| 15 | ears 2 | Image | Right ear | Rotation (3 kf) |
| 16 | ears | Image | Left ear | Rotation (3 kf) |
| 17 | face | Image | Face fill | None |
| 18 | fc fill 2 | Image | Face fill overlay 2 | None |
| 19 | collar | Image | Collar (clothing) | None |
| 20 | fc fill | Image | Face fill overlay | None |
| 21 | body Outlines | Shape | Body outline | None |
| 22 | body | Null | Body anchor/parent | Scale (3 kf), Rotation (2 kf) |
| 23 | side arm Outlines | Shape | Right arm | Position (2 kf), Rotation (2 kf) |
| 24 | arm stroke Outlines | Shape | Right arm outline | None |
| 25 | arm fill Outlines | Shape | Right arm fill | Rotation (6 kf) |
| 26 | BG | Image | Background | None |
| 27 | Shape Layer 1 | Shape | Background shape | None |

**12 layers have animation** (Position, Rotation, Scale keyframes), **16 layers are static**.

## Proposed Changes

### App Setup

#### [MODIFY] [pyproject.toml](file:///home/sukumar-poddar/Desktop/json_svg/pyproject.toml)
- Add `streamlit-lottie` dependency for rendering Lottie animations in Streamlit

---

### Main App

#### [MODIFY] [main.py](file:///home/sukumar-poddar/Desktop/json_svg/main.py)
- Replace hello-world boilerplate with a full Streamlit app that:
  1. **Renders the Lottie animation** using `streamlit-lottie` so the user can see the SVG character
  2. **Shows a sidebar** with the layer hierarchy and body part mapping table
  3. **Displays animated properties** for each layer with keyframe counts
  4. **Allows selecting individual layers** to inspect their transform properties (Position, Rotation, Scale, Opacity, etc.)
  5. **Color-codes** animated vs static layers for easy identification
  6. **Identifies body part categories**: Head (face, ears, expressions), Body (body, collar), Arms (arm fill/stroke, hand, thumb, side arm), Accessories (bag sling, stars), Background

## Verification Plan

### Manual Verification
1. Run the Streamlit app:
   ```
   cd /home/sukumar-poddar/Desktop/json_svg && uv run streamlit run main.py
   ```
2. Verify the Lottie animation renders and plays in the browser
3. Verify the layer table shows all 28 layers with correct body part labels
4. Verify animated layers are clearly distinguished from static ones
5. Verify clicking on a layer shows its transform properties
