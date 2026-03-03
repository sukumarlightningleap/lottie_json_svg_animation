"""
Lottie Emotion Viewer — Happy & Sad States
=============================================
Shows Happy (Untitled file.json) and Sad (modified.json) side by side
with download buttons for both.

Run:
    uv run streamlit run deploy_app.py
"""

import json
import os
import streamlit as st
from streamlit_lottie import st_lottie

# ── Config ───────────────────────────────────────────────────────────────────

BASE_DIR = os.path.dirname(__file__)
HAPPY_FILE = os.path.join(BASE_DIR, "Untitled file.json")
SAD_FILE = os.path.join(BASE_DIR, "modified.json")

st.set_page_config(page_title="Emotion Viewer", page_icon="🎭", layout="wide")

# ── Styling ──────────────────────────────────────────────────────────────────

st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .main-title {
        text-align: center;
        font-size: 2.4rem;
        font-weight: 700;
        background: linear-gradient(135deg, #f7971e 0%, #ffd200 50%, #667eea 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        text-align: center;
        color: #888;
        font-size: 1.05rem;
        margin-bottom: 2rem;
    }
    .emotion-label {
        text-align: center;
        font-size: 1.4rem;
        font-weight: 700;
        padding: 0.5rem 0;
        border-radius: 10px;
        margin-bottom: 0.5rem;
    }
    .happy-label {
        background: linear-gradient(135deg, #f7971e, #ffd200);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .sad-label {
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .card {
        background: linear-gradient(145deg, #1e1e2e, #2a2a3e);
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid rgba(255,255,255,0.08);
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }
    .stApp { background-color: #0e0e1a; }
    header[data-testid="stHeader"] { background-color: #0e0e1a; }

    /* Download button styling */
    .stDownloadButton > button {
        width: 100%;
        border-radius: 10px;
        font-weight: 600;
    }
</style>
""",
    unsafe_allow_html=True,
)

# ── Load JSON ────────────────────────────────────────────────────────────────


@st.cache_data
def load_json(path):
    with open(path) as f:
        return json.load(f)


# ── Title ────────────────────────────────────────────────────────────────────

st.markdown(
    '<div class="main-title">🎭 Emotion Animation Viewer</div>', unsafe_allow_html=True
)
st.markdown(
    '<div class="sub-title">Happy State & Sad State — side by side</div>',
    unsafe_allow_html=True,
)

# ── Sidebar Controls ─────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("### ⚙️ Controls")

    speed = st.slider("Playback speed", 0.1, 3.0, 1.0, 0.1)
    quality = st.selectbox("Render quality", ["high", "medium", "low"], index=0)
    height = st.slider("Player height (px)", 200, 800, 500, 50)

    if st.button("🔄 Reload files", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    st.markdown("---")
    st.markdown("**Files:**")
    st.code(f"Happy: {os.path.basename(HAPPY_FILE)}", language=None)
    st.code(f"Sad:   {os.path.basename(SAD_FILE)}", language=None)

# ── Load Data ────────────────────────────────────────────────────────────────

happy_data = load_json(HAPPY_FILE)
sad_data = load_json(SAD_FILE)

# ── Stats Row ────────────────────────────────────────────────────────────────


def get_stats(data):
    fps = data.get("fr", 24)
    ip = data.get("ip", 0)
    op = data.get("op", 54)
    dur = (op - ip) / fps if fps > 0 else 0
    layers = 0
    for asset in data.get("assets", []):
        if "layers" in asset and len(asset["layers"]) > 10:
            layers = len(asset["layers"])
            break
    return fps, op - ip, dur, layers


h_fps, h_frames, h_dur, h_layers = get_stats(happy_data)
s_fps, s_frames, s_dur, s_layers = get_stats(sad_data)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("Happy FPS", f"{h_fps}")
with c2:
    st.metric("Happy Frames", f"{h_frames}")
with c3:
    st.metric("Sad FPS", f"{s_fps}")
with c4:
    st.metric("Sad Frames", f"{s_frames}")

st.markdown("")

# ── Animation Players — Side by Side ─────────────────────────────────────────

left_col, right_col = st.columns(2)

with left_col:
    st.markdown(
        '<div class="emotion-label happy-label">😊 Happy State (Default json svg)</div>',
        unsafe_allow_html=True,
    )
    st_lottie(
        happy_data,
        speed=speed,
        height=height,
        quality=quality,
        key="happy",
    )
    st.download_button(
        label="⬇️ Download Happy JSON",
        data=json.dumps(happy_data),
        file_name="happy.json",
        mime="application/json",
        use_container_width=True,
    )

with right_col:
    st.markdown(
        '<div class="emotion-label sad-label">😢 Sad State(Modified json svg)</div>',
        unsafe_allow_html=True,
    )
    st_lottie(
        sad_data,
        speed=speed,
        height=height,
        quality=quality,
        key="sad",
    )
    st.download_button(
        label="⬇️ Download Sad JSON",
        data=json.dumps(sad_data),
        file_name="sad.json",
        mime="application/json",
        use_container_width=True,
    )
