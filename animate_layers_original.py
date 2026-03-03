"""
Animate All 28 Layers — Manual Property Editing
=========================================================
Each layer function exposes ALL 7 transform properties (ks sub-props)
as named variables you can manually edit.

12 ANIMATED layers:  Properties with keyframes have keyframe arrays.
16 STATIC layers:    All properties are single editable values (no keyframes yet).

Note: Static layers CAN be animated — just set "a": 1 and provide keyframe arrays.

Workflow:
    Untitled file.json → Python modifies → modified.json → Lottie Player

Run:
    python3 animate_layers.py

Output:
    modified.json  (open in any Lottie player or run: uv run streamlit run app.py)
"""

import os
from lottie_modifier import LottieModifier, EASE_LINEAR, EASE_IN_OUT, EASE_BOUNCE

# ═════════════════════════════════════════════════════════════════════════════
# GLOBAL CONTROLS — edit these to change ALL layers at once
# ═════════════════════════════════════════════════════════════════════════════

INPUT_FILE   = os.path.join(os.path.dirname(__file__), "Untitled file.json")
OUTPUT_FILE  = os.path.join(os.path.dirname(__file__), "modified.json")

TOTAL_FRAMES = 54       # ← CHANGE animation duration (frames)
FPS          = 24       # ← CHANGE frame rate (higher = faster)

# Choose global easing: EASE_LINEAR | EASE_IN_OUT | EASE_BOUNCE
EASING = EASE_LINEAR    # ← CHANGE easing preset


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 1: HAND (Right Hand) — Image Layer
# Animated: Position (8 kf), Rotation (6 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_hand(mod):
    E = EASING

    # ── POSITION (animated: 8 keyframes) ── ks.p
    pos_t0 = 0;   pos_v0 = [61.449,  64.249,  0]   # ← CHANGE [x, y, z] at frame 0
    pos_t1 = 1;   pos_v1 = [54.518,  70.623,  0]   # ← CHANGE at frame 1
    pos_t2 = 2;   pos_v2 = [67.731,  66.884,  0]   # ← CHANGE at frame 2
    pos_t3 = 3;   pos_v3 = [74.303,  57.333,  0]   # ← CHANGE at frame 3
    pos_t4 = 4;   pos_v4 = [88.6,    56.231,  0]   # ← CHANGE at frame 4
    pos_t5 = 5;   pos_v5 = [100.404, 47.887,  0]   # ← CHANGE at frame 5
    pos_t6 = 6;   pos_v6 = [108.746, 47.566,  0]   # ← CHANGE at frame 6
    pos_t7 = 8;   pos_v7 = [132.567, 56.899,  0]   # ← CHANGE at frame 8 (last)

    mod.set_animated_position("hand", [
        {**E, "s": pos_v0, "t": pos_t0},
        {**E, "s": pos_v1, "t": pos_t1},
        {**E, "s": pos_v2, "t": pos_t2},
        {**E, "s": pos_v3, "t": pos_t3},
        {**E, "s": pos_v4, "t": pos_t4},
        {**E, "s": pos_v5, "t": pos_t5},
        {**E, "s": pos_v6, "t": pos_t6},
        {      "s": pos_v7, "t": pos_t7},  # last: no easing
    ])

    # ── ROTATION (animated: 6 keyframes) ── ks.r
    rot_t0 = 0;   rot_v0 = [-27]       # ← CHANGE degrees at frame 0
    rot_t1 = 1;   rot_v1 = [-41.167]   # ← CHANGE at frame 1
    rot_t2 = 2;   rot_v2 = [-32.333]   # ← CHANGE at frame 2
    rot_t3 = 3;   rot_v3 = [-29]       # ← CHANGE at frame 3
    rot_t4 = 6;   rot_v4 = [-12]       # ← CHANGE at frame 6
    rot_t5 = 8;   rot_v5 = [0]         # ← CHANGE at frame 8 (last)

    mod.set_animated_rotation("hand", [
        {**E, "s": rot_v0, "t": rot_t0},
        {**E, "s": rot_v1, "t": rot_t1},
        {**E, "s": rot_v2, "t": rot_t2},
        {**E, "s": rot_v3, "t": rot_t3},
        {**E, "s": rot_v4, "t": rot_t4},
        {      "s": rot_v5, "t": rot_t5},  # last: no easing
    ])

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("hand", *scale)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("hand", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [120.72, 102.769, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("hand", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("hand", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("hand")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 2: BIG FACE (Blush / Cheek) — Image Layer
# Animated: Position (3 kf), Rotation (3 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_big_face(mod):
    E = EASING

    # ── POSITION (animated: 3 keyframes) ── ks.p
    pos_t0 = 0;      pos_v0 = [195.407, 344.686, 0]   # ← CHANGE [x, y, z]
    pos_t1 = 3.6;    pos_v1 = [195.288, 358.382, 0]   # ← CHANGE
    pos_t2 = 7.2;    pos_v2 = [195.407, 344.686, 0]   # ← CHANGE (last)

    mod.set_animated_position("big_face", [
        {**E, "s": pos_v0, "t": pos_t0},
        {**E, "s": pos_v1, "t": pos_t1},
        {      "s": pos_v2, "t": pos_t2},
    ])

    # ── ROTATION (animated: 3 keyframes) ── ks.r
    rot_t0 = 0;    rot_v0 = [0]    # ← CHANGE degrees
    rot_t1 = 4.5;  rot_v1 = [-5]   # ← CHANGE
    rot_t2 = 9;    rot_v2 = [0]    # ← CHANGE (last)

    mod.set_animated_rotation("big_face", [
        {**E, "s": rot_v0, "t": rot_t0},
        {**E, "s": rot_v1, "t": rot_t1},
        {      "s": rot_v2, "t": rot_t2},
    ])

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz]
    mod.set_static_scale("big_face", *scale)

    # ── OPACITY (static) ── ks.o
    opacity = 100             # ← CHANGE 0–100
    mod.set_static_opacity("big_face", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [119.185, 123.306, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("big_face", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("big_face", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("big_face")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 3: FACE CONTOUR (Face Outline) — Image Layer
# Animated: Position (3 kf), Rotation (2 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_face_contour(mod):
    E = EASING

    # ── POSITION (animated: 3 keyframes) ── ks.p
    pos_t0 = 0;   pos_v0 = [456.193, 32.126,  0]   # ← CHANGE [x, y, z]
    pos_t1 = 2;   pos_v1 = [455.117, 46.085,  0]   # ← CHANGE
    pos_t2 = 4;   pos_v2 = [456.193, 32.126,  0]   # ← CHANGE (last)

    mod.set_animated_position("face_contour", [
        {**E, "s": pos_v0, "t": pos_t0},
        {**E, "s": pos_v1, "t": pos_t1},
        {      "s": pos_v2, "t": pos_t2},
    ])

    # ── ROTATION (animated: 2 keyframes) ── ks.r
    rot_t0 = 0;   rot_v0 = [-12]   # ← CHANGE degrees
    rot_t1 = 4;   rot_v1 = [0]     # ← CHANGE (last)

    mod.set_animated_rotation("face_contour", [
        {**E, "s": rot_v0, "t": rot_t0},
        {      "s": rot_v1, "t": rot_t1},
    ])

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz]
    mod.set_static_scale("face_contour", *scale)

    # ── OPACITY (static) ── ks.o
    opacity = 100             # ← CHANGE 0–100
    mod.set_static_opacity("face_contour", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [564.588, 1123.43, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("face_contour", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("face_contour", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("face_contour")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 4: EAR RIGHT (Right Ear) — Image Layer
# Animated: Rotation (3 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_ear_right(mod):
    E = EASING

    # ── POSITION (static) ── ks.p
    position = [696.703, 124.383, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("ear_right", *position)

    # ── ROTATION (animated: 3 keyframes) ── ks.r
    rot_t0 = 3;    rot_v0 = [-4]   # ← CHANGE degrees at frame 3
    rot_t1 = 7;    rot_v1 = [4]    # ← CHANGE at frame 7
    rot_t2 = 11;   rot_v2 = [0]    # ← CHANGE at frame 11 (last)

    mod.set_animated_rotation("ear_right", [
        {**E, "s": rot_v0, "t": rot_t0},
        {**E, "s": rot_v1, "t": rot_t1},
        {      "s": rot_v2, "t": rot_t2},
    ])

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz]
    mod.set_static_scale("ear_right", *scale)

    # ── OPACITY (static) ── ks.o
    opacity = 100            # ← CHANGE 0–100
    mod.set_static_opacity("ear_right", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [438.212, 365.709, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("ear_right", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("ear_right", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("ear_right")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 5: EAR LEFT (Left Ear) — Image Layer
# Animated: Rotation (3 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_ear_left(mod):
    E = EASING

    # ── POSITION (static) ── ks.p
    position = [486.703, 142.383, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("ear_left", *position)

    # ── ROTATION (animated: 3 keyframes) ── ks.r
    rot_t0 = 6;    rot_v0 = [-4]   # ← CHANGE degrees at frame 6
    rot_t1 = 10;   rot_v1 = [2]    # ← CHANGE at frame 10
    rot_t2 = 14;   rot_v2 = [0]    # ← CHANGE at frame 14 (last)

    mod.set_animated_rotation("ear_left", [
        {**E, "s": rot_v0, "t": rot_t0},
        {**E, "s": rot_v1, "t": rot_t1},
        {      "s": rot_v2, "t": rot_t2},
    ])

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz]
    mod.set_static_scale("ear_left", *scale)

    # ── OPACITY (static) ── ks.o
    opacity = 100             # ← CHANGE 0–100
    mod.set_static_opacity("ear_left", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [228.212, 383.709, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("ear_left", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("ear_left", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("ear_left")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 6: ARM FILL LEFT (Left Arm Fill) — Shape Layer
# Animated: Rotation (6 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_arm_fill_left(mod):
    E = EASING

    # ── POSITION (static) ── ks.p
    position = [343.478, 1198.701, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("arm_fill_left", *position)

    # ── ROTATION (animated: 6 keyframes) ── ks.r
    rot_t0 = 0;      rot_v0 = [-112]   # ← CHANGE degrees at frame 0
    rot_t1 = 8;      rot_v1 = [0]      # ← CHANGE at frame 8
    rot_t2 = 11;     rot_v2 = [-6]     # ← CHANGE at frame 11
    rot_t3 = 13.5;   rot_v3 = [0]      # ← CHANGE at frame 13.5
    rot_t4 = 16;     rot_v4 = [-6]     # ← CHANGE at frame 16
    rot_t5 = 19;     rot_v5 = [0]      # ← CHANGE at frame 19 (last)

    mod.set_animated_rotation("arm_fill_left", [
        {**E, "s": rot_v0, "t": rot_t0},
        {**E, "s": rot_v1, "t": rot_t1},
        {**E, "s": rot_v2, "t": rot_t2},
        {**E, "s": rot_v3, "t": rot_t3},
        {**E, "s": rot_v4, "t": rot_t4},
        {      "s": rot_v5, "t": rot_t5},
    ])

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz]
    mod.set_static_scale("arm_fill_left", *scale)

    # ── OPACITY (static) ── ks.o
    opacity = 100            # ← CHANGE 0–100
    mod.set_static_opacity("arm_fill_left", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [287.816, 570.247, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("arm_fill_left", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("arm_fill_left", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("arm_fill_left")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 7: RIGHT EYE — Shape Layer
# Animated: Scale (2 kf), Rotation (2 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_right_eye(mod):
    E = EASING

    # ── POSITION (static) ── ks.p
    position = [798.45,809.252, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("right_eye", *position)

    # ── SCALE (animated: 2 keyframes) ── ks.s
    scl_t0 = 27;   scl_v0 = [100, 23,  100]   # ← CHANGE [sx, sy, sz] at frame 27
    scl_t1 = 29;   scl_v1 = [100, 100, 100]   # ← CHANGE at frame 29 (last)

    mod.set_animated_scale("right_eye", [
        {**E, "s": scl_v0, "t": scl_t0},
        {      "s": scl_v1, "t": scl_t1},
    ])

    # ── ROTATION (animated: 2 keyframes) ── ks.r
    rot_t0 = 27;   rot_v0 = [13]   # ← CHANGE degrees at frame 27
    rot_t1 = 29;   rot_v1 = [1]    # ← CHANGE at frame 29 (last)

    mod.set_animated_rotation("right_eye", [
        {**E, "s": rot_v0, "t": rot_t0},
        {      "s": rot_v1, "t": rot_t1},
    ])

    # ── OPACITY (static) ── ks.o
    opacity = 100            # ← CHANGE 0–100
    mod.set_static_opacity("right_eye", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [57.362, 154.64, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("right_eye", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("right_eye", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("right_eye")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 8: LEFT EYE — Shape Layer
# Animated: Scale (2 kf), Rotation (2 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_left_eye(mod):
    E = EASING

    # ── POSITION (static) ── ks.p
    position = [798.45, 809.252, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("left_eye", *position)

    # ── SCALE (animated: 2 keyframes) ── ks.s
    scl_t0 = 4;   scl_v0 = [100, 100, 100]   # ← CHANGE [sx, sy, sz] at frame 4
    scl_t1 = 6;   scl_v1 = [100, 23,  100]   # ← CHANGE at frame 6 (last)

    mod.set_animated_scale("left_eye", [
        {**E, "s": scl_v0, "t": scl_t0},
        {      "s": scl_v1, "t": scl_t1},
    ])

    # ── ROTATION (animated: 2 keyframes) ── ks.r
    rot_t0 = 4;   rot_v0 = [1]    # ← CHANGE degrees at frame 4
    rot_t1 = 6;   rot_v1 = [13]   # ← CHANGE at frame 6 (last)

    mod.set_animated_rotation("left_eye", [
        {**E, "s": rot_v0, "t": rot_t0},
        {      "s": rot_v1, "t": rot_t1},
    ])

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("left_eye", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [57.362, 154.64, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("left_eye", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("left_eye", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("left_eye")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 9: MOUTH — Shape Layer
# Animated: Scale (3 kf), Rotation (3 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_mouth(mod):
    E = EASING

    # ── POSITION (static) ── ks.p
    position = [457.024, 740.375, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("mouth", *position)

    # ── SCALE (animated: 3 keyframes) ── ks.s
    scl_t0 = 4;   scl_v0 = [100, 100, 100]   # ← CHANGE [sx, sy, sz] at frame 4
    scl_t1 = 6;   scl_v1 = [100, 23,  100]   # ← CHANGE at frame 6
    scl_t2 = 8;   scl_v2 = [100, 100, 100]   # ← CHANGE at frame 8 (last)

    mod.set_animated_scale("mouth", [
        {**E, "s": scl_v0, "t": scl_t0},
        {**E, "s": scl_v1, "t": scl_t1},
        {      "s": scl_v2, "t": scl_t2},
    ])

    # ── ROTATION (animated: 3 keyframes) ── ks.r
    rot_t0 = 4;   rot_v0 = [1]    # ← CHANGE degrees at frame 4
    rot_t1 = 6;   rot_v1 = [13]   # ← CHANGE at frame 6
    rot_t2 = 8;   rot_v2 = [0]    # ← CHANGE at frame 8 (last)

    mod.set_animated_rotation("mouth", [
        {**E, "s": rot_v0, "t": rot_t0},
        {**E, "s": rot_v1, "t": rot_t1},
        {      "s": rot_v2, "t": rot_t2},
    ])

    # ── OPACITY (static) ── ks.o
    opacity = 100            # ← CHANGE 0–100
    mod.set_static_opacity("mouth", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [57.362, 154.64, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("mouth", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("mouth", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("mouth")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 10: SIDE ARM (Right Arm) — Shape Layer
# Animated: Position (2 kf), Rotation (2 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_side_arm(mod):
    E = EASING

    # ── POSITION (animated: 2 keyframes) ── ks.p
    pos_t0 = 4;    pos_v0 = [658.389, 164.848, 0]   # ← CHANGE [x, y, z] at frame 4
    pos_t1 = 12;   pos_v1 = [655.044, 196.673, 0]   # ← CHANGE at frame 12 (last)

    mod.set_animated_position("side_arm", [
        {**E, "s": pos_v0, "t": pos_t0},
        {      "s": pos_v1, "t": pos_t1},
    ])

    # ── ROTATION (animated: 2 keyframes) ── ks.r
    rot_t0 = 4;    rot_v0 = [-6]   # ← CHANGE degrees at frame 4
    rot_t1 = 12;   rot_v1 = [0]    # ← CHANGE at frame 12 (last)

    mod.set_animated_rotation("side_arm", [
        {**E, "s": rot_v0, "t": rot_t0},
        {      "s": rot_v1, "t": rot_t1},
    ])

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz]
    mod.set_static_scale("side_arm", *scale)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("side_arm", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [41.523, 117.151, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("side_arm", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("side_arm", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("side_arm")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 11: ARM FILL RIGHT (Right Arm Fill) — Shape Layer
# Animated: Rotation (6 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_arm_fill_right(mod):
    E = EASING

    # ── POSITION (static) ── ks.p
    position = [343.478, 1198.701, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("arm_fill_right", *position)

    # ── ROTATION (animated: 6 keyframes) ── ks.r
    rot_t0 = 0;      rot_v0 = [-112]   # ← CHANGE degrees at frame 0
    rot_t1 = 8;      rot_v1 = [0]      # ← CHANGE at frame 8
    rot_t2 = 11;     rot_v2 = [-6]     # ← CHANGE at frame 11
    rot_t3 = 13.5;   rot_v3 = [0]      # ← CHANGE at frame 13.5
    rot_t4 = 16;     rot_v4 = [-6]     # ← CHANGE at frame 16
    rot_t5 = 19;     rot_v5 = [0]      # ← CHANGE at frame 19 (last)

    mod.set_animated_rotation("arm_fill_right", [
        {**E, "s": rot_v0, "t": rot_t0},
        {**E, "s": rot_v1, "t": rot_t1},
        {**E, "s": rot_v2, "t": rot_t2},
        {**E, "s": rot_v3, "t": rot_t3},
        {**E, "s": rot_v4, "t": rot_t4},
        {      "s": rot_v5, "t": rot_t5},
    ])

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz]
    mod.set_static_scale("arm_fill_right", *scale)

    # ── OPACITY (static) ── ks.o
    opacity = 100            # ← CHANGE 0–100
    mod.set_static_opacity("arm_fill_right", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [287.816, 570.247, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("arm_fill_right", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("arm_fill_right", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("arm_fill_right")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# LAYER 12: BODY (Body Anchor) — Null Layer
# Animated: Scale (3 kf), Rotation (2 kf)
# ═════════════════════════════════════════════════════════════════════════════

def animate_body(mod):
    E = EASING

    # ── POSITION (static) ── ks.p
    position = [1238.793, 1856.372, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("body", *position)

    # ── SCALE (animated: 3 keyframes) ── ks.s
    scl_t0 = 0;   scl_v0 = [100, 100, 100]   # ← CHANGE [sx, sy, sz] at frame 0
    scl_t1 = 9;   scl_v1 = [100, 103, 100]   # ← CHANGE at frame 9
    scl_t2 = 18;  scl_v2 = [100, 100, 100]   # ← CHANGE at frame 18 (last)

    mod.set_animated_scale("body", [
        {**E, "s": scl_v0, "t": scl_t0},
        {**E, "s": scl_v1, "t": scl_t1},
        {      "s": scl_v2, "t": scl_t2},
    ])

    # ── ROTATION (animated: 2 keyframes) ── ks.r
    rot_t0 = 0;   rot_v0 = [-6]   # ← CHANGE degrees at frame 0
    rot_t1 = 8;   rot_v1 = [0]    # ← CHANGE at frame 8 (last)

    mod.set_animated_rotation("body", [
        {**E, "s": rot_v0, "t": rot_t0},
        {      "s": rot_v1, "t": rot_t1},
    ])

    # ── OPACITY (static) ── ks.o
    opacity = 100             # ← CHANGE 0–100
    mod.set_static_opacity("body", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [441.469, 466.691, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("body", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("body", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("body")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 13: THUMB (Right Hand Thumb) — Image Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_thumb(mod):
    # ── POSITION (static) ── ks.p
    position = [114.762, 114.223, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("thumb", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("thumb", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("thumb", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("thumb", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [73.712, 53.387, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("thumb", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("thumb", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("thumb")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 14: STAR 2 (Star Decoration) — Shape Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_star_2(mod):
    # ── POSITION (static) ── ks.p
    position = [-138.503, -751.47, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("star_2", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("star_2", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("star_2", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("star_2", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [167.274, 275.951, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("star_2", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("star_2", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("star_2")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 15: STAR 1 (Star Decoration) — Shape Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_star_1(mod):
    # ── POSITION (static) ── ks.p
    position = [-138.503, -751.47, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("star_1", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("star_1", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("star_1", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("star_1", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [167.274, 275.951, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("star_1", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("star_1", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("star_1")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 16: BAG SLING (Bag Strap) — Image Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_bag_sling(mod):
    # ── POSITION (static) ── ks.p
    position = [453.309, 214.333, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("bag_sling", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("bag_sling", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("bag_sling", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("bag_sling", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [181.537, 134.475, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("bag_sling", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("bag_sling", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("bag_sling")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 17: SMALL FACE (Blush/Cheek Mark) — Image Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_small_face(mod):
    # ── POSITION (static) ── ks.p
    position = [393.865, 240.319, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("small_face", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("small_face", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("small_face", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("small_face", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [85.486, 69.81, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("small_face", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("small_face", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("small_face")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 18: BODY SIDE STROKE (Body Side Outline) — Shape Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_body_side_stroke(mod):
    # ── POSITION (static) ── ks.p
    position = [658.354, 248.893, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("body_side_stroke", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("body_side_stroke", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("body_side_stroke", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("body_side_stroke", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [49.818, 172.505, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("body_side_stroke", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("body_side_stroke", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("body_side_stroke")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 19: ARM STROKE LEFT (Left Arm Outline) — Shape Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_arm_stroke_left(mod):
    # ── POSITION (static) ── ks.p
    position = [279.711, 567.605, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("arm_stroke_left", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("arm_stroke_left", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("arm_stroke_left", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("arm_stroke_left", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [284.166, 612.355, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("arm_stroke_left", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("arm_stroke_left", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("arm_stroke_left")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 20: EXPRESSIONS (Facial Expressions Base) — Shape Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_expressions(mod):
    # ── POSITION (static) ── ks.p
    position = [646.899, 757.908, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("expressions", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("expressions", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("expressions", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("expressions", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [247.237, 172.173, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("expressions", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("expressions", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("expressions")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 21: FACE FILL (Face Fill) — Image Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_face_fill(mod):
    # ── POSITION (static) ── ks.p
    position = [700.048, 527.911, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("face_fill", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("face_fill", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("face_fill", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("face_fill", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [621.038, 516.324, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("face_fill", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("face_fill", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("face_fill")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 22: FC FILL 2 (Face Fill Overlay 2) — Image Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_fc_fill_2(mod):
    # ── POSITION (static) ── ks.p
    position = [609.391, 752.549, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("fc_fill_2", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("fc_fill_2", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("fc_fill_2", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("fc_fill_2", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [594.621, 457.844, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("fc_fill_2", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("fc_fill_2", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("fc_fill_2")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 23: COLLAR (Collar / Clothing) — Image Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_collar(mod):
    # ── POSITION (static) ── ks.p
    position = [439.942, 101.895, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("collar", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("collar", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("collar", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("collar", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [146.824, 84.382, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("collar", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("collar", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("collar")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 24: FC FILL (Face Fill Overlay) — Image Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_fc_fill(mod):
    # ── POSITION (static) ── ks.p
    position = [609.391, 752.549, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("fc_fill", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("fc_fill", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("fc_fill", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("fc_fill", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [594.621, 457.844, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("fc_fill", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("fc_fill", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("fc_fill")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 25: BODY OUTLINES (Body Outline) — Shape Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_body_outlines(mod):
    # ── POSITION (static) ── ks.p
    position = [441.469, 466.691, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("body_outlines", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("body_outlines", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("body_outlines", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("body_outlines", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [441.469, 466.691, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("body_outlines", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("body_outlines", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("body_outlines")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 26: ARM STROKE RIGHT (Right Arm Outline) — Shape Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_arm_stroke_right(mod):
    # ── POSITION (static) ── ks.p
    position = [279.711, 567.605, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("arm_stroke_right", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("arm_stroke_right", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("arm_stroke_right", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("arm_stroke_right", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [284.166, 612.355, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("arm_stroke_right", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("arm_stroke_right", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("arm_stroke_right")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 27: BG (Background) — Image Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_bg(mod):
    # ── POSITION (static) ── ks.p
    position = [1250, 1000, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("bg", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("bg", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("bg", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("bg", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [1250.25, 1000.25, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("bg", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("bg", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("bg")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# STATIC LAYER 28: BG SHAPE (Background Shape) — Shape Layer
# All properties static
# ═════════════════════════════════════════════════════════════════════════════

def animate_bg_shape(mod):
    # ── POSITION (static) ── ks.p
    position = [1250.25, 1000.25, 0]   # ← CHANGE [x, y, z]
    mod.set_static_position("bg_shape", *position)

    # ── SCALE (static) ── ks.s
    scale = [100, 100, 100]   # ← CHANGE [sx, sy, sz] (percentages)
    mod.set_static_scale("bg_shape", *scale)

    # ── ROTATION (static) ── ks.r
    rotation = 0               # ← CHANGE degrees
    mod.set_static_rotation("bg_shape", rotation)

    # ── OPACITY (static) ── ks.o
    opacity = 100              # ← CHANGE 0–100
    mod.set_static_opacity("bg_shape", opacity)

    # ── ANCHOR POINT (static) ── ks.a
    anchor = [0, 0, 0]   # ← CHANGE pivot [x, y, z]
    mod.set_static_anchor("bg_shape", *anchor)

    # ── SKEW (static) ── ks.sk
    skew = 0                   # ← CHANGE degrees
    mod.set_static_skew("bg_shape", skew)

    # ── SKEW AXIS (static) ── ks.sa
    skew_axis = 0              # ← CHANGE degrees
    layer = mod.get_layer("bg_shape")
    layer["ks"]["sa"] = {"a": 0, "k": skew_axis}


# ═════════════════════════════════════════════════════════════════════════════
# MAIN — Run all 28 layer functions (12 animated + 16 static)
# ═════════════════════════════════════════════════════════════════════════════

def main():
    mod = LottieModifier(INPUT_FILE)

    # Set global timing
    mod.set_frame_rate(FPS)
    mod.set_duration(TOTAL_FRAMES)

    # ── Apply all 12 ANIMATED layers ──
    animate_hand(mod)
    animate_big_face(mod)
    animate_face_contour(mod)
    animate_ear_right(mod)
    animate_ear_left(mod)
    animate_arm_fill_left(mod)
    animate_right_eye(mod)
    animate_left_eye(mod)
    animate_mouth(mod)
    animate_side_arm(mod)
    animate_arm_fill_right(mod)
    animate_body(mod)

    # ── Apply all 16 STATIC layers ──
    animate_thumb(mod)
    animate_star_2(mod)
    animate_star_1(mod)
    animate_bag_sling(mod)
    animate_small_face(mod)
    animate_body_side_stroke(mod)
    animate_arm_stroke_left(mod)
    animate_expressions(mod)
    animate_face_fill(mod)
    animate_fc_fill_2(mod)
    animate_collar(mod)
    animate_fc_fill(mod)
    animate_body_outlines(mod)
    animate_arm_stroke_right(mod)
    animate_bg(mod)
    animate_bg_shape(mod)

    # Save
    mod.save(OUTPUT_FILE)
    print(f"✅ Saved modified animation → {OUTPUT_FILE}")
    print(f"   All 28 layers processed (12 animated + 16 static).")
    print(f"   Open in any Lottie player to see the result.")
    print(f"   Or run: uv run streamlit run app.py")


if __name__ == "__main__":
    main()

