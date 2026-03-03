"""
Lottie Animation Modifier — Core Library
==========================================
A comprehensive toolkit for programmatic editing of Lottie animation JSON files.

Covers all 10 modification categories:
  1. Transforms      — Position, Scale, Rotation, Opacity, Anchor, Skew
  2. Visibility      — Show/hide layers
  3. Timing          — Frame rate, duration, keyframe shifting
  4. Shapes          — Path vertices, fills, strokes
  5. Colors          — Fill/stroke color changes
  6. Parenting       — Layer hierarchy
  7. Emotions        — Preset emotion states (happy, sad, etc.)
  8. Assets          — Image asset replacement
  9. New Layers      — Inject new shape/text layers
  10. Easing          — Bézier easing curves

Usage:
    from lottie_modifier import LottieModifier

    mod = LottieModifier("animation.json")
    mod.set_static_scale("right_eye", 100, 50, 100)   # half-closed eye
    mod.hide_layer("star_1")                            # hide a star
    mod.apply_emotion("sad")                            # apply sad preset
    modified_data = mod.get_data()
    mod.save("modified.json")
"""

import json
import copy
import os
import base64
from pathlib import Path


# ── Layer Name → Index Map ───────────────────────────────────────────────────
# Canonical mapping for the character composition in animation.json

LAYER_MAP = {
    "hand":             0,
    "thumb":            1,
    "big_face":         2,   # blush / cheek (animated)
    "star_2":           3,
    "star_1":           4,
    "bag_sling":        5,
    "small_face":       6,   # blush / cheek (static)
    "body_side_stroke": 7,
    "arm_stroke_left":  8,
    "arm_fill_left":    9,
    "right_eye":       10,   # expressions Outlines 4
    "left_eye":        11,   # expressions Outlines 3
    "mouth":           12,   # expressions Outlines 2
    "expressions":     13,   # expressions Outlines (base)
    "face_contour":    14,   # fc
    "ear_right":       15,
    "ear_left":        16,
    "face_fill":       17,
    "fc_fill_2":       18,
    "collar":          19,
    "fc_fill":         20,
    "body_outlines":   21,
    "body":            22,   # null anchor
    "side_arm":        23,
    "arm_stroke_right":24,
    "arm_fill_right":  25,
    "bg":              26,
    "bg_shape":        27,
}

# ── Body-Part Display Names ─────────────────────────────────────────────────

BODY_PART_NAMES = {
    "hand":             "Right Hand",
    "thumb":            "Thumb",
    "big_face":         "Blush / Cheek Mark (animated)",
    "star_2":           "Star 2",
    "star_1":           "Star 1",
    "bag_sling":        "Bag Strap",
    "small_face":       "Blush / Cheek Mark (static)",
    "body_side_stroke": "Body Side Outline",
    "arm_stroke_left":  "Left Arm Outline",
    "arm_fill_left":    "Left Arm Fill",
    "right_eye":        "Right Eye",
    "left_eye":         "Left Eye",
    "mouth":            "Mouth",
    "expressions":      "Facial Expressions Base",
    "face_contour":     "Face Outline/Contour",
    "ear_right":        "Right Ear",
    "ear_left":         "Left Ear",
    "face_fill":        "Face Fill",
    "fc_fill_2":        "Face Fill Overlay 2",
    "collar":           "Collar",
    "fc_fill":          "Face Fill Overlay",
    "body_outlines":    "Body Outline",
    "body":             "Body Anchor",
    "side_arm":         "Right Arm",
    "arm_stroke_right": "Right Arm Outline",
    "arm_fill_right":   "Right Arm Fill",
    "bg":               "Background",
    "bg_shape":         "Background Shape",
}

# ── Category Colors ─────────────────────────────────────────────────────────

BODY_PART_CATEGORIES = {
    "hand":             "Arms",
    "thumb":            "Arms",
    "big_face":         "Head",
    "star_2":           "Accessories",
    "star_1":           "Accessories",
    "bag_sling":        "Accessories",
    "small_face":       "Head",
    "body_side_stroke": "Body",
    "arm_stroke_left":  "Arms",
    "arm_fill_left":    "Arms",
    "right_eye":        "Head",
    "left_eye":         "Head",
    "mouth":            "Head",
    "expressions":      "Head",
    "face_contour":     "Head",
    "ear_right":        "Head",
    "ear_left":         "Head",
    "face_fill":        "Head",
    "fc_fill_2":        "Head",
    "collar":           "Body",
    "fc_fill":          "Head",
    "body_outlines":    "Body",
    "body":             "Body",
    "side_arm":         "Arms",
    "arm_stroke_right": "Arms",
    "arm_fill_right":   "Arms",
    "bg":               "Background",
    "bg_shape":         "Background",
}

CATEGORY_ICONS = {
    "Head":        "🟡",
    "Body":        "🔵",
    "Arms":        "🟢",
    "Accessories": "🟣",
    "Background":  "⚪",
}

# ── Easing Presets ───────────────────────────────────────────────────────────

EASE_LINEAR = {
    "o": {"x": 0.167, "y": 0.167},
    "i": {"x": 0.833, "y": 0.833},
}

EASE_IN_OUT = {
    "o": {"x": 0.42, "y": 0.0},
    "i": {"x": 0.58, "y": 1.0},
}

EASE_BOUNCE = {
    "o": {"x": 0.5, "y": 1.6},
    "i": {"x": 0.3, "y": 1.0},
}


# ── Layer Type Names (Lottie spec) ──────────────────────────────────────────

LAYER_TYPE_NAMES = {
    0: "Pre-comp",   1: "Solid",       2: "Image",
    3: "Null/Empty", 4: "Shape",       5: "Text",
    6: "Audio",      7: "Video PH",    8: "Image Seq",
    9: "Video",      10: "Image PH",   11: "Guide",
    12: "Adjustment",13: "Camera",     14: "Light",
}

TRANSFORM_PROP_NAMES = {
    "a": "Anchor Point", "p": "Position", "s": "Scale",
    "r": "Rotation",     "o": "Opacity",  "sk": "Skew",
    "sa": "Skew Axis",
}


# ═════════════════════════════════════════════════════════════════════════════
# LottieModifier class
# ═════════════════════════════════════════════════════════════════════════════

class LottieModifier:
    """
    High-level API for modifying Lottie animation JSON.

    Wraps a deep-copied Lottie dict and provides methods for all 10 categories.
    """

    def __init__(self, source):
        """
        Parameters
        ----------
        source : str or dict
            If str  → file path to load JSON from.
            If dict → raw Lottie data (will be deep-copied internally).
        """
        if isinstance(source, str):
            self._original = load_lottie_json(source)
        else:
            self._original = source
        self._data = copy.deepcopy(self._original)
        self._comp = find_main_composition(self._data)
        if self._comp is None:
            raise ValueError("Could not find main composition in Lottie data")
        self._source_path = source if isinstance(source, str) else None

    # ── accessors ────────────────────────────────────────────────────────

    def get_original(self) -> dict:
        """Return the unmodified original data."""
        return self._original

    def get_data(self) -> dict:
        """Return the current (possibly modified) data."""
        return self._data

    def get_json(self) -> str:
        """Return the current data as a JSON string."""
        return json.dumps(self._data)

    def get_composition(self) -> dict:
        """Return the main character composition."""
        return self._comp

    def get_layers(self) -> list:
        """Return the list of layers in the main composition."""
        return self._comp.get("layers", [])

    def get_layer(self, name_or_index) -> dict:
        """Get a layer by canonical name (str) or index (int)."""
        if isinstance(name_or_index, str):
            return get_layer_by_name(self._comp, name_or_index)
        return get_layer_by_index(self._comp, name_or_index)

    @property
    def frame_rate(self) -> int:
        return self._data.get("fr", 24)

    @property
    def total_frames(self) -> int:
        return self._data.get("op", 54) - self._data.get("ip", 0)

    # ── reset ────────────────────────────────────────────────────────────

    def reset(self):
        """Reset to original state."""
        self._data = copy.deepcopy(self._original)
        self._comp = find_main_composition(self._data)

    # ── save ─────────────────────────────────────────────────────────────

    def save(self, path: str):
        """Save current data to a JSON file."""
        save_lottie_json(self._data, path)

    # ─────────────────────────────────────────────────────────────────────
    # 1. TRANSFORMS (static + animated)
    # ─────────────────────────────────────────────────────────────────────

    def set_static_position(self, name_or_index, x, y, z=0):
        layer = self.get_layer(name_or_index)
        set_static_position(layer, x, y, z)

    def set_static_scale(self, name_or_index, sx, sy, sz=100):
        layer = self.get_layer(name_or_index)
        set_static_scale(layer, sx, sy, sz)

    def set_static_rotation(self, name_or_index, deg):
        layer = self.get_layer(name_or_index)
        set_static_rotation(layer, deg)

    def set_static_opacity(self, name_or_index, value):
        layer = self.get_layer(name_or_index)
        set_static_opacity(layer, value)

    def set_static_anchor(self, name_or_index, x, y, z=0):
        layer = self.get_layer(name_or_index)
        layer["ks"]["a"] = {"a": 0, "k": [x, y, z], "ix": 1}

    def set_static_skew(self, name_or_index, value):
        layer = self.get_layer(name_or_index)
        layer["ks"]["sk"] = {"a": 0, "k": value}

    def set_animated_position(self, name_or_index, keyframes):
        layer = self.get_layer(name_or_index)
        set_animated_position(layer, keyframes)

    def set_animated_scale(self, name_or_index, keyframes):
        layer = self.get_layer(name_or_index)
        set_animated_scale(layer, keyframes)

    def set_animated_rotation(self, name_or_index, keyframes):
        layer = self.get_layer(name_or_index)
        set_animated_rotation(layer, keyframes)

    def set_animated_opacity(self, name_or_index, keyframes):
        layer = self.get_layer(name_or_index)
        layer["ks"]["o"] = {"a": 1, "k": keyframes, "ix": 11}

    # ─────────────────────────────────────────────────────────────────────
    # 2. VISIBILITY
    # ─────────────────────────────────────────────────────────────────────

    def hide_layer(self, name_or_index):
        """Completely hide a layer (hd=true)."""
        layer = self.get_layer(name_or_index)
        layer["hd"] = True

    def show_layer(self, name_or_index):
        """Show a hidden layer (hd=false)."""
        layer = self.get_layer(name_or_index)
        layer["hd"] = False

    def set_layer_hidden(self, name_or_index, hidden: bool):
        """Set hidden state explicitly."""
        layer = self.get_layer(name_or_index)
        layer["hd"] = hidden

    # ─────────────────────────────────────────────────────────────────────
    # 3. TIMING & SPEED
    # ─────────────────────────────────────────────────────────────────────

    def set_frame_rate(self, fps: int):
        """Change the animation frame rate."""
        self._data["fr"] = fps

    def set_duration(self, frames: int):
        """Change the out-point (total frames)."""
        self._data["op"] = self._data.get("ip", 0) + frames

    def set_loop_range(self, ip: int, op: int):
        """Set in-point and out-point for loop range."""
        self._data["ip"] = ip
        self._data["op"] = op

    # ─────────────────────────────────────────────────────────────────────
    # 4 & 5. SHAPES & COLORS (fill/stroke on shape layers)
    # ─────────────────────────────────────────────────────────────────────

    def set_fill_color(self, name_or_index, r, g, b, a=1.0):
        """Set the first fill color found in a shape layer (values 0–1)."""
        layer = self.get_layer(name_or_index)
        _set_fill_color_recursive(layer.get("shapes", []), r, g, b, a)

    def set_stroke_color(self, name_or_index, r, g, b, a=1.0):
        """Set the first stroke color found in a shape layer (values 0–1)."""
        layer = self.get_layer(name_or_index)
        _set_stroke_color_recursive(layer.get("shapes", []), r, g, b, a)

    def set_stroke_width(self, name_or_index, width: float):
        """Set the first stroke width found in a shape layer."""
        layer = self.get_layer(name_or_index)
        _set_stroke_width_recursive(layer.get("shapes", []), width)

    # ─────────────────────────────────────────────────────────────────────
    # 6. PARENTING
    # ─────────────────────────────────────────────────────────────────────

    def set_parent(self, child_name_or_index, parent_name_or_index):
        """Set a layer's parent (move with parent)."""
        child = self.get_layer(child_name_or_index)
        parent = self.get_layer(parent_name_or_index)
        child["parent"] = parent.get("ind")

    def remove_parent(self, name_or_index):
        """Remove a layer's parent link."""
        layer = self.get_layer(name_or_index)
        if "parent" in layer:
            del layer["parent"]

    # ─────────────────────────────────────────────────────────────────────
    # 7. EMOTION PRESETS
    # ─────────────────────────────────────────────────────────────────────

    def apply_emotion(self, emotion: str):
        """
        Apply a named emotion preset.
        Supported: 'happy', 'sad'
        """
        emotion = emotion.lower()
        if emotion == "sad":
            self._apply_sad()
        elif emotion == "happy":
            self.reset()  # original is the happy state
        else:
            raise ValueError(f"Unknown emotion: {emotion}. Supported: happy, sad")

    def _apply_sad(self):
        """Transform the happy character into a sad character."""
        E = EASE_LINEAR

        # 1. Hide stars
        self.set_static_opacity("star_1", 0)
        self.set_static_opacity("star_2", 0)

        # 2. Hide blush / cheek marks
        self.set_static_opacity("big_face", 0)
        self.set_static_opacity("small_face", 0)

        # 3. Close / flatten mouth (sad dash-like line)
        self.set_static_scale("mouth", 100, 15, 100)
        self.set_static_rotation("mouth", 0)

        # 4. Eyes half-closed (sad droopy look)
        for eye in ["right_eye", "left_eye"]:
            self.set_static_scale(eye, 100, 55, 100)
            self.set_static_rotation(eye, 5)

        # 5. Ears droop downward
        self.set_animated_rotation("ear_right", [
            {**E, "s": [0], "t": 0},
            {**E, "s": [-8], "t": 15},
            {"s": [-6], "t": 30},
        ])
        self.set_animated_rotation("ear_left", [
            {**E, "s": [0], "t": 0},
            {**E, "s": [8], "t": 15},
            {"s": [6], "t": 30},
        ])

        # 6. Hand lowered to resting position
        self.set_static_position("hand", 130, 120, 0)
        self.set_static_rotation("hand", 0)

        # 7. Body — remove bouncy animation, add subtle sad sway
        self.set_animated_scale("body", [
            {**E, "s": [100, 100, 100], "t": 0},
            {**E, "s": [100, 99, 100], "t": 18},
            {"s": [100, 100, 100], "t": 36},
        ])
        self.set_animated_rotation("body", [
            {**E, "s": [-1], "t": 0},
            {**E, "s": [1], "t": 27},
            {"s": [-1], "t": 54},
        ])

        # 8. Face contour — slow gentle nod
        self.set_animated_position("face_contour", [
            {**E, "s": [564.588, 1123.43, 0], "t": 0},
            {**E, "s": [564.588, 1127, 0], "t": 27},
            {"s": [564.588, 1123.43, 0], "t": 54},
        ])
        self.set_animated_rotation("face_contour", [
            {**E, "s": [0], "t": 0},
            {**E, "s": [-1], "t": 27},
            {"s": [0], "t": 54},
        ])

        # 9. Side arm — droop downward slowly
        self.set_animated_position("side_arm", [
            {**E, "s": [658.389, 196.673, 0], "t": 0},
            {"s": [658.389, 210, 0], "t": 27},
        ])
        self.set_static_rotation("side_arm", 3)

        # 10. Arm fills — slow gentle motion
        for arm in ["arm_fill_left", "arm_fill_right"]:
            self.set_animated_rotation(arm, [
                {**E, "s": [0], "t": 0},
                {**E, "s": [2], "t": 27},
                {"s": [0], "t": 54},
            ])

    # ─────────────────────────────────────────────────────────────────────
    # BLINK ANIMATION (a composed transform animation)
    # ─────────────────────────────────────────────────────────────────────

    def apply_blink(
        self,
        blink_times: list[int],
        close_duration: int = 2,
        open_duration: int = 2,
        closed_scale_y: int = 10,
    ):
        """
        Make both eyes blink at the given frame times.
        """
        scale_kf = make_blink_scale_keyframes(
            blink_times, close_duration, open_duration, closed_scale_y
        )
        rotation_kf = make_blink_rotation_keyframes(
            blink_times, close_duration, open_duration
        )
        for eye in ["right_eye", "left_eye"]:
            layer = self.get_layer(eye)
            layer["ks"]["s"] = scale_kf
            layer["ks"]["r"] = rotation_kf

    # ─────────────────────────────────────────────────────────────────────
    # 8. ASSETS
    # ─────────────────────────────────────────────────────────────────────

    def replace_image_asset(self, asset_id: str, image_path: str):
        """
        Replace an image asset's data with a new PNG file (base64-encoded).
        """
        for asset in self._data.get("assets", []):
            if asset.get("id") == asset_id:
                with open(image_path, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode("utf-8")
                asset["p"] = f"data:image/png;base64,{b64}"
                asset["e"] = 1
                return
        raise ValueError(f"Asset '{asset_id}' not found")

    # ─────────────────────────────────────────────────────────────────────
    # 9. NEW LAYERS (inject into composition)
    # ─────────────────────────────────────────────────────────────────────

    def add_shape_layer(self, name: str, shapes: list, index: int = 0, **ks_overrides):
        """
        Add a new shape layer at the given index in the composition.
        """
        layer = _make_base_layer(name, ty=4, ind=_next_ind(self._comp))
        layer["shapes"] = shapes
        for k, v in ks_overrides.items():
            layer["ks"][k] = v
        self._comp["layers"].insert(index, layer)

    # ─────────────────────────────────────────────────────────────────────
    # ANALYSIS (from main.py)
    # ─────────────────────────────────────────────────────────────────────

    def analyze_layers(self) -> list[dict]:
        """Analyze all layers and return summary dicts."""
        return [analyze_layer(l, i) for i, l in enumerate(self.get_layers())]


# ═════════════════════════════════════════════════════════════════════════════
# Free functions (low-level API, also used internally)
# ═════════════════════════════════════════════════════════════════════════════

def load_lottie_json(path: str) -> dict:
    """Load a Lottie JSON file."""
    with open(path, "r") as f:
        return json.load(f)


def save_lottie_json(data: dict, path: str):
    """Save Lottie data to a JSON file."""
    with open(path, "w") as f:
        json.dump(data, f)


def find_main_composition(data: dict) -> dict | None:
    """Find the composition with character layers (>10 layers)."""
    for asset in data.get("assets", []):
        if "layers" in asset and len(asset["layers"]) > 10:
            return asset
    return None


def get_layer_by_index(comp: dict, idx: int) -> dict:
    """Get a layer by its position index in the composition."""
    return comp["layers"][idx]


def get_layer_by_name(comp: dict, name: str) -> dict:
    """Get a layer by its canonical name (using LAYER_MAP)."""
    if name not in LAYER_MAP:
        raise KeyError(f"Unknown layer name: '{name}'. Valid: {list(LAYER_MAP.keys())}")
    return comp["layers"][LAYER_MAP[name]]


# ── Static Setters ───────────────────────────────────────────────────────────

def set_static_opacity(layer: dict, value: int):
    layer["ks"]["o"] = {"a": 0, "k": value, "ix": 11}

def set_static_scale(layer: dict, sx: int, sy: int, sz: int = 100):
    layer["ks"]["s"] = {"a": 0, "k": [sx, sy, sz], "ix": 6}

def set_static_rotation(layer: dict, deg: float):
    layer["ks"]["r"] = {"a": 0, "k": deg, "ix": 10}

def set_static_position(layer: dict, x: float, y: float, z: float = 0):
    layer["ks"]["p"] = {"a": 0, "k": [x, y, z], "ix": 2}


# ── Animated Setters ─────────────────────────────────────────────────────────

def set_animated_scale(layer: dict, keyframes: list[dict]):
    layer["ks"]["s"] = {"a": 1, "k": keyframes, "ix": 6}

def set_animated_rotation(layer: dict, keyframes: list[dict]):
    layer["ks"]["r"] = {"a": 1, "k": keyframes, "ix": 10}

def set_animated_position(layer: dict, keyframes: list[dict]):
    layer["ks"]["p"] = {"a": 1, "k": keyframes, "ix": 2}


# ── Keyframe Builders ───────────────────────────────────────────────────────

def make_keyframes(
    times: list[int],
    values: list,
    ease: dict | None = None,
) -> list[dict]:
    """
    Build a list of keyframe dicts.

    Parameters
    ----------
    times  : list of frame numbers
    values : list of values (same length as times). Each can be a single
             number (rotation/opacity) or a list [x, y, z] (position/scale).
    ease   : easing dict to apply to all but the last keyframe.
    """
    if ease is None:
        ease = EASE_LINEAR
    kfs = []
    for i, (t, v) in enumerate(zip(times, values)):
        kf = {"t": t}
        kf["s"] = v if isinstance(v, list) else [v]
        if i < len(times) - 1:
            kf.update(ease)
        kfs.append(kf)
    return kfs


def make_blink_scale_keyframes(
    blink_times: list[int],
    close_duration: int,
    open_duration: int,
    closed_scale_y: int,
    open_scale_y: int = 100,
) -> dict:
    """Build Scale keyframes for synchronized eye blinking."""
    kfs = []
    for t in blink_times:
        t_closed = t + close_duration
        t_open = t_closed + open_duration
        kfs.append({**EASE_LINEAR, "s": [100, open_scale_y, 100], "t": t})
        kfs.append({**EASE_LINEAR, "s": [100, closed_scale_y, 100], "t": t_closed})
        kfs.append({"s": [100, open_scale_y, 100], "t": t_open})
    return {"a": 1, "k": kfs, "ix": 6}


def make_blink_rotation_keyframes(
    blink_times: list[int],
    close_duration: int,
    open_duration: int,
    open_rotation: int = 1,
    closed_rotation: int = 13,
) -> dict:
    """Build Rotation keyframes synchronized with the blink."""
    kfs = []
    for t in blink_times:
        t_closed = t + close_duration
        t_open = t_closed + open_duration
        kfs.append({**EASE_LINEAR, "s": [open_rotation], "t": t})
        kfs.append({**EASE_LINEAR, "s": [closed_rotation], "t": t_closed})
        kfs.append({"s": [open_rotation], "t": t_open})
    return {"a": 1, "k": kfs, "ix": 10}


# ── Layer Analysis ───────────────────────────────────────────────────────────

def has_animation(prop: dict) -> bool:
    if isinstance(prop, dict):
        return prop.get("a", 0) == 1
    return False

def count_keyframes(prop: dict) -> int:
    if isinstance(prop, dict) and prop.get("a", 0) == 1:
        kfs = prop.get("k", [])
        return len(kfs) if isinstance(kfs, list) else 0
    return 0

def get_static_value(prop: dict):
    if isinstance(prop, dict) and prop.get("a", 0) == 0:
        return prop.get("k")
    return None


def analyze_layer(layer: dict, idx: int) -> dict:
    """Analyze a single layer and return a summary dict."""
    ty = layer.get("ty", -1)
    nm = layer.get("nm", "Unknown")
    ks = layer.get("ks", {})
    hidden = layer.get("hd", False)

    # Reverse-lookup canonical name
    canonical = None
    for cname, cidx in LAYER_MAP.items():
        if cidx == idx:
            canonical = cname
            break

    body_part = BODY_PART_NAMES.get(canonical, nm) if canonical else nm
    category = BODY_PART_CATEGORIES.get(canonical, "Unknown") if canonical else "Unknown"
    layer_type = LAYER_TYPE_NAMES.get(ty, f"Unknown({ty})")

    animated_props = {}
    static_props = {}
    for key, display_name in TRANSFORM_PROP_NAMES.items():
        prop = ks.get(key)
        if prop is None:
            continue
        if has_animation(prop):
            animated_props[display_name] = {
                "keyframes": count_keyframes(prop),
                "data": prop.get("k", []),
            }
        else:
            static_props[display_name] = get_static_value(prop)

    num_shapes = len(layer.get("shapes", [])) if ty == 4 else 0

    return {
        "index": idx,
        "name": nm,
        "canonical": canonical,
        "type": layer_type,
        "type_id": ty,
        "hidden": hidden,
        "body_part": body_part,
        "category": category,
        "animated_props": animated_props,
        "static_props": static_props,
        "num_shapes": num_shapes,
        "parent": layer.get("parent"),
    }


# ── Shape helpers (recursive) ────────────────────────────────────────────────

def _set_fill_color_recursive(shapes: list, r, g, b, a=1.0):
    for shape in shapes:
        if shape.get("ty") == "fl":
            shape["c"] = {"a": 0, "k": [r, g, b, a], "ix": 4}
            return
        if "it" in shape:
            _set_fill_color_recursive(shape["it"], r, g, b, a)

def _set_stroke_color_recursive(shapes: list, r, g, b, a=1.0):
    for shape in shapes:
        if shape.get("ty") == "st":
            shape["c"] = {"a": 0, "k": [r, g, b, a], "ix": 3}
            return
        if "it" in shape:
            _set_stroke_color_recursive(shape["it"], r, g, b, a)

def _set_stroke_width_recursive(shapes: list, width: float):
    for shape in shapes:
        if shape.get("ty") == "st":
            shape["w"] = {"a": 0, "k": width, "ix": 5}
            return
        if "it" in shape:
            _set_stroke_width_recursive(shape["it"], width)


# ── Internal helpers ─────────────────────────────────────────────────────────

def _next_ind(comp: dict) -> int:
    """Find the next available 'ind' value in the composition."""
    max_ind = 0
    for layer in comp.get("layers", []):
        ind = layer.get("ind", 0)
        if ind > max_ind:
            max_ind = ind
    return max_ind + 1


def _make_base_layer(name: str, ty: int = 4, ind: int = 0) -> dict:
    """Create a minimal base layer dict."""
    return {
        "ty": ty,
        "nm": name,
        "sr": 1,
        "st": 0,
        "op": 54,
        "ip": 0,
        "hd": False,
        "ddd": 0,
        "bm": 0,
        "hasMask": False,
        "ao": 0,
        "ind": ind,
        "ks": {
            "a": {"a": 0, "k": [0, 0, 0], "ix": 1},
            "s": {"a": 0, "k": [100, 100, 100], "ix": 6},
            "sk": {"a": 0, "k": 0},
            "p": {"a": 0, "k": [0, 0], "ix": 2},
            "r": {"a": 0, "k": 0, "ix": 10},
            "sa": {"a": 0, "k": 0},
            "o": {"a": 0, "k": 100, "ix": 11},
        },
    }
