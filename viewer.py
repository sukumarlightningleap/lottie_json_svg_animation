"""
Lottie Animation Viewer — Fresh & Clean
========================================
Visualizes modified.json (and optionally the original) side by side.

Run:
    uv run streamlit run viewer.py
"""

import json
import os
import streamlit as st
from streamlit_lottie import st_lottie

# ── Config ───────────────────────────────────────────────────────────────────

BASE_DIR      = os.path.dirname(__file__)
MODIFIED_FILE = os.path.join(BASE_DIR, "modified.json")
ORIGINAL_FILE = os.path.join(BASE_DIR, "Untitled file.json")

st.set_page_config(page_title="Lottie Viewer", page_icon="🎬", layout="wide")

# ── Styling ──────────────────────────────────────────────────────────────────

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .main-title {
        text-align: center;
        font-size: 2.2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        text-align: center;
        color: #888;
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    .card {
        background: linear-gradient(145deg, #1e1e2e, #2a2a3e);
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid rgba(255,255,255,0.08);
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }
    .stat-label { color: #aaa; font-size: 0.85rem; }
    .stat-value { color: #fff; font-size: 1.1rem; font-weight: 600; }
    .stApp { background-color: #0e0e1a; }
    header[data-testid="stHeader"] { background-color: #0e0e1a; }
</style>
""", unsafe_allow_html=True)


# ── Load JSON ────────────────────────────────────────────────────────────────

@st.cache_data
def load_json(path):
    with open(path) as f:
        return json.load(f)


# ── Title ────────────────────────────────────────────────────────────────────

st.markdown('<div class="main-title">🎬 Lottie Animation Viewer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Preview your modified animation</div>', unsafe_allow_html=True)

# ── Sidebar Controls ─────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("### ⚙️ Controls")

    show_original = st.toggle("Show original side-by-side", value=True)

    speed = st.slider("Playback speed", 0.1, 3.0, 1.0, 0.1)

    quality = st.selectbox("Render quality", ["high", "medium", "low"], index=0)

    height = st.slider("Player height (px)", 200, 800, 500, 50)

    if st.button("🔄 Reload files", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    st.markdown("---")
    st.markdown("**Files:**")
    st.code(f"Modified: {os.path.basename(MODIFIED_FILE)}", language=None)
    st.code(f"Original: {os.path.basename(ORIGINAL_FILE)}", language=None)


# ── Load Data ────────────────────────────────────────────────────────────────

modified_data = load_json(MODIFIED_FILE)
original_data = load_json(ORIGINAL_FILE) if show_original else None

# ── Stats Row ────────────────────────────────────────────────────────────────

fps = modified_data.get("fr", 24)
ip = modified_data.get("ip", 0)
op = modified_data.get("op", 54)
duration_sec = (op - ip) / fps if fps > 0 else 0

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Frame Rate", f"{fps} fps")
with col2:
    st.metric("Total Frames", f"{op - ip}")
with col3:
    st.metric("Duration", f"{duration_sec:.2f}s")
with col4:
    num_layers = 0
    for asset in modified_data.get("assets", []):
        if "layers" in asset and len(asset["layers"]) > 10:
            num_layers = len(asset["layers"])
            break
    st.metric("Layers", num_layers)

st.markdown("")

# ── Animation Players ────────────────────────────────────────────────────────

if show_original and original_data:
    left_col, right_col = st.columns(2)

    with left_col:
        st.markdown("#### 📂 Original")
        st_lottie(
            original_data,
            speed=speed,
            height=height,
            quality=quality,
            key="original",
        )

    with right_col:
        st.markdown("#### ✨ Modified")
        st_lottie(
            modified_data,
            speed=speed,
            height=height,
            quality=quality,
            key="modified",
        )
else:
    st.markdown("#### ✨ Modified Animation")
    st_lottie(
        modified_data,
        speed=speed,
        height=height,
        quality=quality,
        key="modified_solo",
    )

# ── Download ─────────────────────────────────────────────────────────────────

st.markdown("---")
st.download_button(
    label="⬇️ Download modified.json",
    data=json.dumps(modified_data),
    file_name="modified.json",
    mime="application/json",
)
