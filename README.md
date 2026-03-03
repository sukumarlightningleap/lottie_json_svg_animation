# 🎭 Lottie JSON/SVG Animation — Emotion States

A Python toolkit for programmatically editing **Lottie JSON** animations. Modify layer transforms (position, rotation, scale, opacity, etc.), replace image assets, and preview results in a **Streamlit** web app.

## ✨ Features

- **28-layer animation control** — Edit every transform property (position, rotation, scale, opacity, anchor, skew) for all layers
- **Emotion states** — Happy (original) and Sad (modified) animation variants
- **Image asset replacement** — Swap embedded images (e.g. face, background) with edited versions
- **Streamlit viewer** — Side-by-side preview of Happy & Sad states with download buttons
- **Easing presets** — Linear, ease-in-out, and bounce easing support
- **Keyframe editing** — Full control over animated and static properties

## 📁 Project Structure

```
├── animate_layers.py          # Main script — edit all 28 layer animations
├── lottie_modifier.py         # Core library — LottieModifier class
├── deploy_app.py              # Streamlit app — Happy/Sad side-by-side + downloads
├── viewer.py                  # Streamlit viewer — original vs modified
├── app.py                     # Alternative Streamlit viewer
├── extract_image.py           # Extract embedded images from Lottie JSON
├── fix_transparency.py        # Fix image transparency issues
├── Untitled file.json         # Original Lottie animation (Happy state)
├── modified.json              # Modified animation output (Sad state)
├── extracted_images/          # Extracted & edited image assets
├── pyproject.toml             # Python project config (uv)
└── index.html                 # Standalone HTML Lottie player
```

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) package manager

### Install & Run

```bash
# Clone the repo
git clone https://github.com/6206297928/lottie_json_svg_animation.git
cd lottie_json_svg_animation

# Install dependencies
uv sync

# Generate the modified (Sad) animation
uv run animate_layers.py

# Launch the Emotion Viewer
uv run streamlit run deploy_app.py
```

## 🎬 Usage

### Generate Modified Animation

Edit `animate_layers.py` to change layer properties, then run:

```bash
uv run animate_layers.py
```

This reads `Untitled file.json` → applies modifications → outputs `modified.json`.

### Preview in Browser

```bash
# Side-by-side Happy & Sad viewer with downloads
uv run streamlit run deploy_app.py

# Original vs Modified viewer
uv run streamlit run viewer.py
```

### Editing Layers

Each of the 28 layers has a dedicated function in `animate_layers.py`:

```python
# Example: Change hand position keyframes
def animate_hand(mod):
    pos_v0 = [61.449, 64.249, 0]  # ← CHANGE [x, y, z] at frame 0
    pos_v1 = [54.518, 70.623, 0]  # ← CHANGE at frame 1
    ...
```

Properties you can edit per layer:
- **Position** — `[x, y, z]`
- **Rotation** — degrees
- **Scale** — `[sx, sy, sz]` percentages
- **Opacity** — 0–100
- **Anchor Point** — pivot `[x, y, z]`
- **Skew / Skew Axis** — degrees

### Replacing Images

```python
mod.replace_image_asset("image_5", "extracted_images/image_5_edited.png")
```

## 🛠️ Dependencies

- `streamlit` — Web app framework
- `streamlit-lottie` — Lottie animation player for Streamlit
- `pillow` — Image processing
- `numpy` — Numerical operations

## 📄 License

MIT
