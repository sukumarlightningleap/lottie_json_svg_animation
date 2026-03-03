"""
Unified Lottie Animation Editor
================================
A single Streamlit app that provides:
  - Viewer mode        → Layer analysis & animation preview
  - Blink Animator     → Synchronized eye blink controls
  - Emotion Presets    → Switch between Happy / Sad states
  - Custom Modifier    → Modify any layer's transform properties via sliders

All modes use lottie_modifier.py as the backend.
"""

import json
import os
import streamlit as st
from streamlit_lottie import st_lottie

from lottie_modifier import (
    LottieModifier,
    LAYER_MAP,
    BODY_PART_NAMES,
    BODY_PART_CATEGORIES,
    CATEGORY_ICONS,
    TRANSFORM_PROP_NAMES,
)


# ── Configuration ────────────────────────────────────────────────────────────

ANIMATION_FILE = os.path.join(os.path.dirname(__file__), "animation.json")

TOTAL_FRAMES = 54
FRAME_RATE = 24

# Default blink parameters
DEFAULT_BLINK_CLOSE_DURATION = 2
DEFAULT_BLINK_OPEN_DURATION = 2
DEFAULT_EYE_CLOSED_SCALE_Y = 10

MODES = ["🎭 Viewer", "👁️ Blink Animator", "😊 Emotion Presets", "🎛️ Custom Modifier"]


# ── Page config ──────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Lottie Animation Editor",
    page_icon="🎬",
    layout="wide",
)

st.markdown("""
<style>
    .main-header {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.3rem;
    }
    .sub-header {
        font-size: 1rem;
        color: #888;
        text-align: center;
        margin-bottom: 2rem;
    }
    .animated-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2px 10px;
        border-radius: 12px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    .static-badge {
        display: inline-block;
        background: #555;
        color: white;
        padding: 2px 10px;
        border-radius: 12px;
        font-size: 0.8rem;
    }
    .change-item {
        padding: 4px 0;
        border-bottom: 1px solid #333;
    }
</style>
""", unsafe_allow_html=True)


# ── Helper: render comparison ────────────────────────────────────────────────

def render_comparison(original_data: dict, modified_data: dict,
                      left_label="😊 Original", right_label="✨ Modified"):
    """Render side-by-side original vs modified animations."""
    col1, col2 = st.columns(2)
    with col1:
        st.subheader(left_label)
        st_lottie(original_data, height=450, key="original")
    with col2:
        st.subheader(right_label)
        st_lottie(modified_data, height=450, key="modified")


def render_download(modifier: LottieModifier, filename: str = "modified_animation.json"):
    """Render download button for the modified JSON."""
    st.divider()
    st.download_button(
        label="⬇️ Download Modified Animation JSON",
        data=modifier.get_json(),
        file_name=filename,
        mime="application/json",
    )


# ═════════════════════════════════════════════════════════════════════════════
# MODE: Viewer
# ═════════════════════════════════════════════════════════════════════════════

def mode_viewer(modifier: LottieModifier):
    """Layer analysis & animation preview."""
    st.markdown('<p class="main-header">🎭 Lottie Viewer & Body Part Analyzer</p>',
                unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Explore body-part layers and their properties</p>',
                unsafe_allow_html=True)

    data = modifier.get_original()
    meta = {
        "Name": data.get("nm", "N/A"),
        "Dimensions": f'{data.get("w", "?")} × {data.get("h", "?")}',
        "Frame Rate": data.get("fr", "?"),
        "Duration": f'{data.get("ip", 0)} → {data.get("op", 0)} frames',
        "Version": data.get("v", "?"),
        "Assets": len(data.get("assets", [])),
    }

    col_anim, col_info = st.columns([1, 1.2])

    with col_anim:
        st.subheader("🎬 Animation Preview")
        st_lottie(data, height=450, key="viewer_preview")
        with st.expander("📋 Metadata", expanded=False):
            for k, v in meta.items():
                st.markdown(f"**{k}:** {v}")

    summaries = modifier.analyze_layers()

    with col_info:
        st.subheader("🧩 Body Part Layers")
        num_animated = sum(1 for s in summaries if s["animated_props"])
        num_static = sum(1 for s in summaries if not s["animated_props"])
        st.caption(f"Total: **{len(summaries)}** — Animated: **{num_animated}** | Static: **{num_static}**")

        legend = "  ".join(f"{icon} {cat}" for cat, icon in CATEGORY_ICONS.items())
        st.markdown(f"**Categories:** {legend}")
        st.divider()

        for summary in summaries:
            icon = CATEGORY_ICONS.get(summary["category"], "❓")
            is_animated = bool(summary["animated_props"])
            anim_tag = "🔴 Animated" if is_animated else "⚫ Static"

            label = (f"{icon} **Layer {summary['index']}** — `{summary['name']}` "
                     f"→ _{summary['body_part']}_ ({summary['type']}) [{anim_tag}]")

            with st.expander(label, expanded=False):
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown(f"**Body Part:** {summary['body_part']}")
                    st.markdown(f"**Category:** {summary['category']}")
                    st.markdown(f"**Type:** {summary['type']}")
                    if summary["num_shapes"]:
                        st.markdown(f"**Shape Groups:** {summary['num_shapes']}")
                    if summary["parent"] is not None:
                        st.markdown(f"**Parent:** {summary['parent']}")
                with c2:
                    if summary["animated_props"]:
                        st.markdown("##### ✨ Animated Properties")
                        for prop_name, prop_info in summary["animated_props"].items():
                            st.markdown(
                                f'<span class="animated-badge">{prop_name}</span> '
                                f"— **{prop_info['keyframes']}** keyframes",
                                unsafe_allow_html=True,
                            )
                            with st.popover(f"🔍 {prop_name}"):
                                st.json(prop_info["data"])
                    else:
                        st.markdown("_No animated properties._")

                if summary["static_props"]:
                    st.markdown("**Static Values:**")
                    props_md = " | ".join(f"`{k}` = `{v}`" for k, v in summary["static_props"].items())
                    st.markdown(props_md)

    # Summary table
    st.divider()
    st.subheader("📊 Layer Summary Table")
    import pandas as pd
    rows = []
    for s in summaries:
        anim_str = ", ".join(f"{k} ({v['keyframes']} kf)" for k, v in s["animated_props"].items())
        rows.append({
            "#": s["index"],
            "Name": s["name"],
            "Body Part": s["body_part"],
            "Category": s["category"],
            "Type": s["type"],
            "Animated?": "✅" if s["animated_props"] else "❌",
            "Properties": anim_str or "—",
        })
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)


# ═════════════════════════════════════════════════════════════════════════════
# MODE: Blink Animator
# ═════════════════════════════════════════════════════════════════════════════

def mode_blink(modifier: LottieModifier):
    """Synchronized eye blink controls."""
    st.markdown('<p class="main-header">👁️ Eye Blink Animator</p>',
                unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Make both eyes blink together</p>',
                unsafe_allow_html=True)

    st.sidebar.header("⚙️ Blink Settings")
    st.sidebar.markdown("**Parameters**")
    close_dur = st.sidebar.slider("Close duration (frames)", 1, 5, DEFAULT_BLINK_CLOSE_DURATION)
    open_dur = st.sidebar.slider("Open duration (frames)", 1, 5, DEFAULT_BLINK_OPEN_DURATION)
    closed_sy = st.sidebar.slider("Closed Scale Y", 0, 50, DEFAULT_EYE_CLOSED_SCALE_Y)

    st.sidebar.divider()
    num_blinks = st.sidebar.slider("Number of blinks", 1, 4, 2)

    blink_times = []
    for i in range(num_blinks):
        default_frame = int(TOTAL_FRAMES * (i + 1) / (num_blinks + 1))
        max_frame = TOTAL_FRAMES - (close_dur + open_dur + 2)
        t = st.sidebar.slider(
            f"Blink {i + 1} start frame",
            0, max_frame,
            min(default_frame, max_frame),
            key=f"blink_{i}",
        )
        blink_times.append(t)
    blink_times.sort()

    st.sidebar.divider()
    st.sidebar.markdown(f"**Frame Rate:** {FRAME_RATE} fps")
    st.sidebar.markdown(f"**Total Frames:** {TOTAL_FRAMES}")
    st.sidebar.markdown(f"**Blink frames:** {blink_times}")

    # Apply blink
    modifier.reset()
    modifier.apply_blink(blink_times, close_dur, open_dur, closed_sy)

    render_comparison(modifier.get_original(), modifier.get_data(),
                      "🎬 Original", "✨ Both Eyes Blink")

    # Keyframe inspector
    with st.expander("🔍 View Modified Keyframes", expanded=False):
        for eye in ["right_eye", "left_eye"]:
            layer = modifier.get_layer(eye)
            st.markdown(f"**{BODY_PART_NAMES[eye]}** (`{layer['nm']}`)")
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**Scale Keyframes:**")
                st.json(layer["ks"]["s"])
            with c2:
                st.markdown("**Rotation Keyframes:**")
                st.json(layer["ks"]["r"])

    render_download(modifier, "animation_blink.json")


# ═════════════════════════════════════════════════════════════════════════════
# MODE: Emotion Presets
# ═════════════════════════════════════════════════════════════════════════════

def mode_emotion(modifier: LottieModifier):
    """Switch between emotion presets."""
    st.markdown('<p class="main-header">😊 Emotion Presets</p>',
                unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Transform the character\'s emotion</p>',
                unsafe_allow_html=True)

    emotion = st.sidebar.radio("Choose Emotion", ["Happy (Original)", "Sad"], index=1)
    emotion_key = "happy" if "Happy" in emotion else "sad"

    modifier.reset()
    modifier.apply_emotion(emotion_key)

    emoji = "😊" if emotion_key == "happy" else "😢"
    render_comparison(modifier.get_original(), modifier.get_data(),
                      "😊 Happy (Original)", f"{emoji} {emotion_key.capitalize()}")

    # Changes list for sad
    if emotion_key == "sad":
        st.divider()
        with st.expander("📝 Changes Applied", expanded=True):
            changes = [
                ("⭐ Stars", "Hidden (opacity → 0)"),
                ("😊 Blush / Cheeks", "Hidden (opacity → 0)"),
                ("👄 Mouth", "Flattened to a closed dash (Scale Y → 15%)"),
                ("👁️ Eyes", "Half-closed / droopy (Scale Y → 55%, slight rotation)"),
                ("👂 Ears", "Drooping downward (slow rotation animation)"),
                ("🖐️ Hand", "Lowered to resting position (no waving)"),
                ("🫁 Body", "Removed bounce, added subtle sad sway"),
                ("😶 Face Contour", "Removed head bob, slow gentle nod"),
                ("💪 Arms", "Drooping with slow gentle motion"),
            ]
            for icon_label, desc in changes:
                st.markdown(f"**{icon_label}:** {desc}")

    render_download(modifier, f"animation_{emotion_key}.json")


# ═════════════════════════════════════════════════════════════════════════════
# MODE: Custom Modifier
# ═════════════════════════════════════════════════════════════════════════════

def mode_custom(modifier: LottieModifier):
    """Modify any layer's transform properties via sliders."""
    st.markdown('<p class="main-header">🎛️ Custom Modifier</p>',
                unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Modify any layer\'s transform properties</p>',
                unsafe_allow_html=True)

    modifier.reset()

    # Layer selection
    layer_names = list(LAYER_MAP.keys())
    display_names = [f"{LAYER_MAP[n]:2d} — {BODY_PART_NAMES.get(n, n)}" for n in layer_names]
    selected_display = st.sidebar.selectbox("Select Layer", display_names, index=10)  # default: right_eye
    selected_idx = display_names.index(selected_display)
    selected_name = layer_names[selected_idx]

    st.sidebar.divider()
    st.sidebar.markdown(f"**Layer:** {BODY_PART_NAMES.get(selected_name, selected_name)}")
    st.sidebar.markdown(f"**Index:** {LAYER_MAP[selected_name]}")

    # Transform controls
    st.sidebar.subheader("Transform Overrides")

    modify_scale = st.sidebar.checkbox("Override Scale", value=True)
    scale_x = 100
    scale_y = 100
    if modify_scale:
        scale_x = st.sidebar.slider("Scale X", 0, 200, 100)
        scale_y = st.sidebar.slider("Scale Y", 0, 200, 100)
        modifier.set_static_scale(selected_name, scale_x, scale_y, 100)

    modify_rotation = st.sidebar.checkbox("Override Rotation")
    if modify_rotation:
        rotation = st.sidebar.slider("Rotation (deg)", -180, 180, 0)
        modifier.set_static_rotation(selected_name, rotation)

    modify_opacity = st.sidebar.checkbox("Override Opacity")
    if modify_opacity:
        opacity = st.sidebar.slider("Opacity", 0, 100, 100)
        modifier.set_static_opacity(selected_name, opacity)

    modify_position = st.sidebar.checkbox("Override Position")
    if modify_position:
        # Get current position as default
        layer = modifier.get_layer(selected_name)
        cur_p = layer["ks"].get("p", {}).get("k", [0, 0, 0])
        if isinstance(cur_p, list) and len(cur_p) >= 2:
            default_x, default_y = int(cur_p[0]), int(cur_p[1])
        else:
            default_x, default_y = 0, 0
        pos_x = st.sidebar.slider("Position X", -500, 2000, default_x)
        pos_y = st.sidebar.slider("Position Y", -500, 2000, default_y)
        modifier.set_static_position(selected_name, pos_x, pos_y, 0)

    render_comparison(modifier.get_original(), modifier.get_data(),
                      "🎬 Original", "✨ Modified")
    render_download(modifier, "animation_custom.json")


# ═════════════════════════════════════════════════════════════════════════════
# Main
# ═════════════════════════════════════════════════════════════════════════════

def main():
    # Mode selector
    mode = st.sidebar.selectbox("🎬 Mode", MODES, index=0)

    # Load modifier
    modifier = LottieModifier(ANIMATION_FILE)

    if mode == MODES[0]:
        mode_viewer(modifier)
    elif mode == MODES[1]:
        mode_blink(modifier)
    elif mode == MODES[2]:
        mode_emotion(modifier)
    elif mode == MODES[3]:
        mode_custom(modifier)


if __name__ == "__main__":
    main()
