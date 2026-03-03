"""
Lottie Animation — All 10 Categories Sample
=============================================
A simple script demonstrating all 10 animation editing categories
on the RIGHT EYE layer using LottieModifier.

Workflow:
    animation.json → Python modifies → modified.json → Lottie Player renders

Run:
    python animate_all_categories_sample.py

Output:
    modified.json  (open in any Lottie player to see the result)

──────────────────────────────────────────────────────────────────────
KEY JSON VARIABLES REFERENCE
──────────────────────────────────────────────────────────────────────

Each layer has a "ks" (keyframe settings) object with these transform props:

  KEY     │ NAME         │ FORMAT                           │ WHAT IT DOES
  ────────┼──────────────┼──────────────────────────────────┼─────────────────────
  ks.p    │ Position     │ {a:0/1, k:[x,y,z],    ix:2}     │ Move layer (x, y)
  ks.s    │ Scale        │ {a:0/1, k:[sx,sy,sz],  ix:6}    │ Resize layer
  ks.r    │ Rotation     │ {a:0/1, k:degrees,     ix:10}   │ Rotate layer
  ks.o    │ Opacity      │ {a:0/1, k:value,       ix:11}   │ 0=invisible, 100=visible
  ks.a    │ Anchor Point │ {a:0/1, k:[x,y,z],     ix:1}    │ Pivot point for rotation
  ks.sk   │ Skew         │ {a:0,   k:value}                │ Slant/distort layer

  a=0  → STATIC  (k holds a single value)
  a=1  → ANIMATED (k holds a list of keyframes)

  Keyframe format: {t: frame, s: [values], o: {x,y}, i: {x,y}}
    t = time (frame number)
    s = start value at this keyframe
    o = out-tangent (Bézier ease-out)
    i = in-tangent  (Bézier ease-in)

Other important JSON fields:
  hd         → Layer visibility    (true = hidden, false = shown)
  fr         → Frame rate          (top-level, e.g. 24 fps)
  ip / op    → In-point/Out-point  (total frames = op - ip)
  parent     → Index of parent layer (for hierarchy)
  shapes     → Shape data (for shape layers, ty=4)
  assets     → Image assets (base64 encoded PNGs)

Easing presets (inside keyframes):
  Linear:     o:{x:0.167, y:0.167}, i:{x:0.833, y:0.833}
  Ease InOut: o:{x:0.42,  y:0.0},   i:{x:0.58,  y:1.0}
  Bounce:     o:{x:0.5,   y:1.6},   i:{x:0.3,   y:1.0}
"""

import os
from lottie_modifier import LottieModifier, EASE_LINEAR, EASE_IN_OUT, EASE_BOUNCE

ANIMATION_FILE = os.path.join(os.path.dirname(__file__), "animation.json")
OUTPUT_FILE = os.path.join(os.path.dirname(__file__), "modified.json")


def apply_all_10_categories(mod: LottieModifier):
    """
    Apply all 10 animation categories to the RIGHT EYE layer as a sample.
    
    ★ CHANGE THE VALUES BELOW TO SEE DIFFERENT ANIMATION EFFECTS ★
    
    Each section explains:
      - Which JSON key controls the animation
      - What format the key uses (static vs animated)
      - What values you can change
    """

    # Choose your easing preset for all animated keyframes:
    # Options: EASE_LINEAR, EASE_IN_OUT, EASE_BOUNCE
    E = EASE_LINEAR     # ← CHANGE THIS to try different motion curves (Category 10)

    total_frames = 54   # ← CHANGE THIS to adjust animation duration  (Category 3)

    # ─────────────────────────────────────────────────────────────────────
    # CATEGORY 1: TRANSFORMS
    # These are the most impactful — all live inside layer["ks"]
    # ─────────────────────────────────────────────────────────────────────

    # 1a. ANIMATED SCALE  →  JSON key: ks.s
    #     Format: {a:1, k:[keyframes], ix:6}
    #     Each keyframe: {t: frame, s: [sx, sy, sz]}
    #     Change eye_scale_y to control how "closed" the eye gets (0 = fully shut)
    eye_scale_y = 30    # ← CHANGE THIS (0–100)
    mod.set_animated_scale("right_eye", [
        {**E, "s": [100, 100,         100], "t": 0},
        {**E, "s": [100, eye_scale_y, 100], "t": total_frames // 2},
        {     "s": [100, 100,         100], "t": total_frames},
    ])

    # 1b. ANIMATED ROTATION  →  JSON key: ks.r
    #     Format: {a:1, k:[keyframes], ix:10}
    #     Each keyframe: {t: frame, s: [degrees]}
    #     Change degrees to tilt the eye
    tilt_degrees = 10.0  # ← CHANGE THIS (-30 to 30)
    mod.set_animated_rotation("right_eye", [
        {**E, "s": [0],             "t": 0},
        {**E, "s": [tilt_degrees],  "t": total_frames // 2},
        {     "s": [0],             "t": total_frames},
    ])

    # 1c. STATIC OPACITY  →  JSON key: ks.o
    #     Format: {a:0, k:value, ix:11}
    #     value: 0 = invisible, 100 = fully visible
    opacity = 100        # ← CHANGE THIS (0–100)
    mod.set_static_opacity("right_eye", opacity)

    # 1d. ANIMATED POSITION  →  JSON key: ks.p
    #     Format: {a:1, k:[keyframes], ix:2}
    #     Each keyframe: {t: frame, s: [x, y, z]}
    #     Change y_offset to move the eye up/down
    y_offset = 5.0       # ← CHANGE THIS (-20 to 20)
    base_x, base_y = 477, 1065   # default right_eye position
    mod.set_animated_position("right_eye", [
        {**E, "s": [base_x, base_y,            0], "t": 0},
        {**E, "s": [base_x, base_y + y_offset,  0], "t": total_frames // 2},
        {     "s": [base_x, base_y,            0], "t": total_frames},
    ])

    # 1e. STATIC SKEW  →  JSON key: ks.sk
    #     Format: {a:0, k:value}
    #     Slants/distorts the layer
    skew = 5.0           # ← CHANGE THIS (-30 to 30)
    mod.set_static_skew("right_eye", skew)

    # 1f. STATIC ANCHOR  →  JSON key: ks.a
    #     Format: {a:0, k:[x,y,z], ix:1}
    #     Sets the pivot point for rotation/scale
    mod.set_static_anchor("right_eye", 0, 0, 0)

    # ─────────────────────────────────────────────────────────────────────
    # CATEGORY 2: VISIBILITY
    # JSON key: hd  (true = hidden, false = shown)
    # ─────────────────────────────────────────────────────────────────────
    mod.hide_layer("star_1")      # hd → true  (star disappears)
    mod.hide_layer("star_2")      # hd → true
    mod.show_layer("right_eye")   # hd → false (ensure eye is visible)

    # ─────────────────────────────────────────────────────────────────────
    # CATEGORY 3: TIMING & SPEED
    # JSON keys: fr (frame rate), ip (in-point), op (out-point)
    # Higher fr = faster playback
    # ─────────────────────────────────────────────────────────────────────
    fps = 24             # ← CHANGE THIS (6–60, higher = faster)
    mod.set_frame_rate(fps)
    mod.set_duration(total_frames)

    # ─────────────────────────────────────────────────────────────────────
    # CATEGORY 4 & 5: SHAPES & COLORS
    # JSON keys (only for shape layers, ty=4):
    #   Fill:   shapes[].it[].ty:"fl" → c.k = [r, g, b, a]  (values 0–1)
    #   Stroke: shapes[].it[].ty:"st" → c.k and w.k
    # ─────────────────────────────────────────────────────────────────────
    mod.set_fill_color("right_eye", 0.1, 0.1, 0.1, 1.0)  # ← CHANGE RGB (0–1)
    mod.set_stroke_width("right_eye", 3.0)                  # ← CHANGE (0.5–10)

    # ─────────────────────────────────────────────────────────────────────
    # CATEGORY 6: PARENTING
    # JSON key: parent  (index of parent layer)
    # Child layer follows parent's transforms
    # ─────────────────────────────────────────────────────────────────────
    mod.set_parent("right_eye", "body")  # eye follows body anchor

    # ─────────────────────────────────────────────────────────────────────
    # CATEGORY 7: EMOTION PRESETS
    # This is a composite — combines transforms, visibility, colors
    # across MULTIPLE layers. Example:
    #   mod.apply_emotion("sad")
    # We skip it here since we're manually applying each category above.
    # ─────────────────────────────────────────────────────────────────────

    # ─────────────────────────────────────────────────────────────────────
    # CATEGORY 8: ASSET SWAPPING
    # JSON key: assets[].p (base64 PNG data URI)
    # Replace an image asset with a new PNG file:
    #   mod.replace_image_asset("image_0", "new_hand.png")
    # Uncomment below with a real image path to test.
    # ─────────────────────────────────────────────────────────────────────
    # mod.replace_image_asset("image_0", "new_image.png")

    # ─────────────────────────────────────────────────────────────────────
    # CATEGORY 9: NEW LAYERS
    # JSON: inject a new layer dict into composition["layers"]
    # Needs: ty=4 (shape), nm (name), ind, ks (transforms), shapes
    # ─────────────────────────────────────────────────────────────────────
    sparkle_shapes = [
        {
            "ty": "gr",
            "nm": "Sparkle",
            "it": [
                {
                    "ty": "el",   # Ellipse shape
                    "nm": "Sparkle Circle",
                    "d": 1,
                    "s": {"a": 0, "k": [15, 15], "ix": 2},
                    "p": {"a": 0, "k": [500, 1050], "ix": 3},
                },
                {
                    "ty": "fl",   # Fill
                    "nm": "Fill",
                    "c": {"a": 0, "k": [1, 1, 0.8, 1], "ix": 4},
                    "o": {"a": 0, "k": 70, "ix": 5},
                    "r": 1, "bm": 0,
                },
                {
                    "ty": "tr",   # Transform
                    "p": {"a": 0, "k": [0, 0], "ix": 2},
                    "a": {"a": 0, "k": [0, 0], "ix": 1},
                    "s": {"a": 0, "k": [100, 100], "ix": 3},
                    "r": {"a": 0, "k": 0, "ix": 6},
                    "o": {"a": 0, "k": 100, "ix": 7},
                    "sk": {"a": 0, "k": 0, "ix": 4},
                    "sa": {"a": 0, "k": 0, "ix": 5},
                    "nm": "Transform",
                },
            ],
        }
    ]
    mod.add_shape_layer("Sparkle", sparkle_shapes, index=0)

    # ─────────────────────────────────────────────────────────────────────
    # CATEGORY 10: EASING / MOTION CURVES
    # Already applied above — the `E` variable at the top controls this.
    # Inside each keyframe:
    #   "o": {"x": float, "y": float}  → out-tangent
    #   "i": {"x": float, "y": float}  → in-tangent
    # Change E = EASE_BOUNCE at the top to see bouncy motion.
    # ─────────────────────────────────────────────────────────────────────


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    mod = LottieModifier(ANIMATION_FILE)
    apply_all_10_categories(mod)
    mod.save(OUTPUT_FILE)
    print(f"✅ Saved modified animation → {OUTPUT_FILE}")
    print(f"   Open in any Lottie player to see the result.")
    print(f"   Or run: uv run streamlit run app.py")
