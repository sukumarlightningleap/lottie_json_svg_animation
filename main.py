"""
Lottie SVG Viewer & Body Part Analyzer
=======================================
A Streamlit app that:
1. Renders a Lottie animation from its JSON file
2. Identifies which layers correspond to which body parts
3. Shows animated vs static properties for each layer
4. Allows exploring individual layers and their transform properties
"""

import json
import streamlit as st
from streamlit_lottie import st_lottie
import os

# ── Configuration ────────────────────────────────────────────────────────────

ANIMATION_FILE = os.path.join(os.path.dirname(__file__), "animation.json")

# Layer type mapping (Lottie spec)
LAYER_TYPE_NAMES = {
    0: "Pre-comp",
    1: "Solid",
    2: "Image",
    3: "Null/Empty",
    4: "Shape",
    5: "Text",
    6: "Audio",
    7: "Video Placeholder",
    8: "Image Sequence",
    9: "Video",
    10: "Image Placeholder",
    11: "Guide",
    12: "Adjustment",
    13: "Camera",
    14: "Light",
}

# Body part identification mapping
BODY_PART_MAP = {
    "hand": {"part": "Right Hand", "category": "Arms"},
    "thumb": {"part": "Thumb (right hand)", "category": "Arms"},
    "big face": {"part": "Blush / Cheek Mark", "category": "Head"},
    "star line Outlines 2": {"part": "Star Decoration", "category": "Accessories"},
    "star line Outlines": {"part": "Star Decoration", "category": "Accessories"},
    "bag sling": {"part": "Bag Strap", "category": "Accessories"},
    "small face": {"part": "Blush / Cheek Mark", "category": "Head"},
    "body side stroke Outlines": {"part": "Body Side Outline", "category": "Body"},
    "arm stroke Outlines 2": {"part": "Left Arm Outline", "category": "Arms"},
    "arm fill Outlines 2": {"part": "Left Arm Fill", "category": "Arms"},
    "expressions Outlines 4": {"part": "Right Eye", "category": "Head"},
    "expressions Outlines 3": {"part": "Left Eye", "category": "Head"},
    "expressions Outlines 2": {"part": "Mouth", "category": "Head"},
    "expressions Outlines": {"part": "Facial Expressions Base", "category": "Head"},
    "fc": {"part": "Face Outline/Contour", "category": "Head"},
    "ears 2": {"part": "Right Ear", "category": "Head"},
    "ears": {"part": "Left Ear", "category": "Head"},
    "face": {"part": "Face Fill", "category": "Head"},
    "fc fill 2": {"part": "Face Fill Overlay 2", "category": "Head"},
    "collar": {"part": "Collar (Clothing)", "category": "Body"},
    "fc fill": {"part": "Face Fill Overlay", "category": "Head"},
    "body Outlines": {"part": "Body Outline", "category": "Body"},
    "body": {"part": "Body Anchor/Parent", "category": "Body"},
    "side arm Outlines": {"part": "Right Arm", "category": "Arms"},
    "arm stroke Outlines": {"part": "Right Arm Outline", "category": "Arms"},
    "arm fill Outlines": {"part": "Right Arm Fill", "category": "Arms"},
    "BG": {"part": "Background", "category": "Background"},
    "Shape Layer 1": {"part": "Background Shape", "category": "Background"},
}

# Category colors for visual grouping
CATEGORY_COLORS = {
    "Head": "🟡",
    "Body": "🔵",
    "Arms": "🟢",
    "Accessories": "🟣",
    "Background": "⚪",
}

# Transform property display names
TRANSFORM_PROPS = {
    "a": "Anchor Point",
    "p": "Position",
    "s": "Scale",
    "r": "Rotation",
    "o": "Opacity",
    "sk": "Skew",
    "sa": "Skew Axis",
}


# ── Helpers ──────────────────────────────────────────────────────────────────

def load_lottie_json(path: str) -> dict:
    """Load and return the Lottie JSON data."""
    with open(path, "r") as f:
        return json.load(f)


def has_animation(prop: dict) -> bool:
    """Check whether a Lottie property dict contains keyframe animation."""
    if isinstance(prop, dict):
        return prop.get("a", 0) == 1
    return False


def count_keyframes(prop: dict) -> int:
    """Count keyframes in an animated property."""
    if isinstance(prop, dict) and prop.get("a", 0) == 1:
        kfs = prop.get("k", [])
        if isinstance(kfs, list):
            return len(kfs)
    return 0


def get_static_value(prop: dict):
    """Return the static value (or None if animated)."""
    if isinstance(prop, dict) and prop.get("a", 0) == 0:
        return prop.get("k")
    return None


def find_main_composition(data: dict) -> dict | None:
    """Walk the asset tree and return the composition with the character layers."""
    for asset in data.get("assets", []):
        if "layers" in asset and len(asset["layers"]) > 10:
            return asset
    return None


def analyze_layer(layer: dict) -> dict:
    """Analyze a single layer and return a summary dict."""
    ty = layer.get("ty", -1)
    nm = layer.get("nm", "Unknown")
    ks = layer.get("ks", {})
    hidden = layer.get("hd", False)

    body_info = BODY_PART_MAP.get(nm, {"part": nm, "category": "Unknown"})
    layer_type = LAYER_TYPE_NAMES.get(ty, f"Unknown({ty})")

    animated_props = {}
    static_props = {}

    for key, display_name in TRANSFORM_PROPS.items():
        prop = ks.get(key)
        if prop is None:
            continue
        if has_animation(prop):
            animated_props[display_name] = {
                "keyframes": count_keyframes(prop),
                "data": prop.get("k", []),
            }
        else:
            val = get_static_value(prop)
            static_props[display_name] = val

    num_shapes = 0
    if ty == 4 and "shapes" in layer:
        num_shapes = len(layer.get("shapes", []))

    return {
        "name": nm,
        "type": layer_type,
        "type_id": ty,
        "hidden": hidden,
        "body_part": body_info["part"],
        "category": body_info["category"],
        "animated_props": animated_props,
        "static_props": static_props,
        "num_shapes": num_shapes,
        "parent": layer.get("parent"),
    }


# ── Page config ──────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Lottie SVG Viewer",
    page_icon="🎭",
    layout="wide",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────

st.markdown("""
<style>
    .main-header {
        font-size: 2rem;
        font-weight: 700;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 0.5rem;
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
    .stExpander {
        border: 1px solid #333 !important;
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    st.markdown('<p class="main-header">🎭 Lottie SVG Viewer & Body Part Analyzer</p>',
                unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Read a Lottie JSON, render the animation, '
                'and explore body-part layers and their animated properties</p>',
                unsafe_allow_html=True)

    # Load animation data
    lottie_data = load_lottie_json(ANIMATION_FILE)

    # ── Top-level info ───────────────────────────────────────────────────
    meta = {
        "Name": lottie_data.get("nm", "N/A"),
        "Dimensions": f'{lottie_data.get("w", "?")} × {lottie_data.get("h", "?")}',
        "Frame Rate": lottie_data.get("fr", "?"),
        "Duration (frames)": f'{lottie_data.get("ip", 0)} → {lottie_data.get("op", 0)}',
        "Lottie Version": lottie_data.get("v", "?"),
        "Num Assets": len(lottie_data.get("assets", [])),
    }

    # ── Layout ───────────────────────────────────────────────────────────
    col_anim, col_info = st.columns([1, 1.2])

    with col_anim:
        st.subheader("🎬 Animation Preview")
        st_lottie(lottie_data, height=450, key="lottie_preview")

        with st.expander("📋 Animation Metadata", expanded=False):
            for k, v in meta.items():
                st.markdown(f"**{k}:** {v}")

    # ── Layer analysis ───────────────────────────────────────────────────
    comp = find_main_composition(lottie_data)
    if comp is None:
        st.error("Could not find the main character composition in the JSON.")
        return

    layers = comp.get("layers", [])
    layer_summaries = [analyze_layer(l) for l in layers]

    with col_info:
        st.subheader("🧩 Body Part Layers")
        st.caption(f"Total layers: **{len(layers)}** — "
                   f"Animated: **{sum(1 for s in layer_summaries if s['animated_props'])}** | "
                   f"Static: **{sum(1 for s in layer_summaries if not s['animated_props'])}**")

        # Category legend
        legend = "  ".join(f"{emoji} {cat}" for cat, emoji in CATEGORY_COLORS.items())
        st.markdown(f"**Categories:** {legend}")
        st.divider()

        for idx, summary in enumerate(layer_summaries):
            emoji = CATEGORY_COLORS.get(summary["category"], "❓")
            is_animated = bool(summary["animated_props"])
            anim_tag = "🔴 Animated" if is_animated else "⚫ Static"

            label = (f"{emoji} **Layer {idx}** — `{summary['name']}` "
                     f"→ _{summary['body_part']}_ ({summary['type']}) [{anim_tag}]")

            with st.expander(label, expanded=False):
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown(f"**Body Part:** {summary['body_part']}")
                    st.markdown(f"**Category:** {summary['category']}")
                    st.markdown(f"**Layer Type:** {summary['type']}")
                    if summary["num_shapes"]:
                        st.markdown(f"**Shape Groups:** {summary['num_shapes']}")
                    if summary["parent"] is not None:
                        st.markdown(f"**Parent Layer Index:** {summary['parent']}")

                with c2:
                    if summary["animated_props"]:
                        st.markdown("##### ✨ Animated Properties")
                        for prop_name, prop_info in summary["animated_props"].items():
                            kf_count = prop_info["keyframes"]
                            st.markdown(
                                f'<span class="animated-badge">{prop_name}</span> '
                                f"— **{kf_count}** keyframes",
                                unsafe_allow_html=True,
                            )

                            # Show keyframe values for inspection
                            with st.popover(f"🔍 View `{prop_name}` keyframes"):
                                st.json(prop_info["data"])
                    else:
                        st.markdown("_No animated transform properties._")

                # Static properties
                if summary["static_props"]:
                    st.markdown("**Static Transform Values:**")
                    props_md = " | ".join(
                        f"`{k}` = `{v}`" for k, v in summary["static_props"].items()
                    )
                    st.markdown(props_md)

    # ── Summary table ────────────────────────────────────────────────────
    st.divider()
    st.subheader("📊 Full Layer Summary Table")

    import pandas as pd

    rows = []
    for idx, s in enumerate(layer_summaries):
        anim_str = ", ".join(
            f"{k} ({v['keyframes']} kf)" for k, v in s["animated_props"].items()
        )
        rows.append({
            "#": idx,
            "Layer Name": s["name"],
            "Body Part": s["body_part"],
            "Category": s["category"],
            "Type": s["type"],
            "Animated?": "✅" if s["animated_props"] else "❌",
            "Animated Properties": anim_str or "—",
        })

    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)


if __name__ == "__main__":
    main()
