# Lottie Animation Properties Reference

A comprehensive guide to the JSON properties that drive animation in your Lottie file (`animation.json`).

---

## 1. `ks` — Keyframe Settings (Transform Properties)

The `ks` object lives on **every layer** and is the **primary driver of all animation**. It contains sub-properties that can each be **static** (fixed value) or **animated** (keyframed over time).

### Sub-Properties of `ks`

| Property | Key | Type | What it does | Example Use |
|---|---|---|---|---|
| **Position** | `p` | `[x, y, z]` | Move a layer | Slide hand up/down, shift face |
| **Scale** | `s` | `[sx, sy, sz]` (percentages) | Resize a layer | Squish eyes for blink (sy→10), grow/shrink body |
| **Rotation** | `r` | degrees (single number) | Rotate a layer | Tilt ears, wave arm, head tilt |
| **Opacity** | `o` | 0–100 (single number) | Show/hide a layer | Hide stars (0), fade blush in/out |
| **Anchor Point** | `a` | `[x, y, z]` | Set pivot point for rotation | Change where an arm rotates from |
| **Skew** | `sk` | degrees (single number) | Slant/distort a layer | Wind effect on hair |
| **Skew Axis** | `sa` | degrees (single number) | Axis for skew | Control skew direction |

### Static vs Animated Structure

**Static** (`"a": 0`) — fixed value, no animation:
```json
"r": {
  "a": 0,
  "k": 0,
  "ix": 10
}
```
- `"a": 0` → animation flag OFF
- `"k"` → single fixed value (rotation stays at 0°)
- `"ix"` → property index (internal identifier)

**Animated** (`"a": 1`) — keyframed over time:
```json
"r": {
  "a": 1,
  "k": [
    { "t": 0,  "s": [0],  "o": {"x": 0.167, "y": 0.167}, "i": {"x": 0.833, "y": 0.833} },
    { "t": 24, "s": [15], "o": {"x": 0.167, "y": 0.167}, "i": {"x": 0.833, "y": 0.833} },
    { "t": 48, "s": [0] }
  ],
  "ix": 10
}
```
- `"a": 1` → animation flag ON
- `"k"` → array of keyframe objects
- Each keyframe has:
  - `"t"` → frame number (time)
  - `"s"` → value at this frame (always an array)
  - `"o"` → out tangent (Bézier easing) — **omit on last keyframe**
  - `"i"` → in tangent (Bézier easing) — **omit on last keyframe**

---

## 2. Other Top-Level Animation Properties

| Property | Key | What it controls |
|---|---|---|
| **Frame Rate** | `fr` | Playback speed (currently 24 fps) |
| **In Point** | `ip` | Start frame (currently 0) |
| **Out Point** | `op` | End frame (currently 54) — defines duration |
| **Hidden** | `hd` | `true` to completely hide a layer |
| **Parent** | `parent` | Link layer to a parent layer's `ind` value |

---

## 3. Easing Presets

Each keyframe's `"i"` (in tangent) and `"o"` (out tangent) control the Bézier easing curve:

| Preset | `o` (out tangent) | `i` (in tangent) | Feel |
|---|---|---|---|
| **Linear** | `{x: 0.167, y: 0.167}` | `{x: 0.833, y: 0.833}` | Constant speed |
| **Ease In/Out** | `{x: 0.42, y: 0.0}` | `{x: 0.58, y: 1.0}` | Smooth, natural |
| **Bounce** | `{x: 0.5, y: 1.6}` | `{x: 0.3, y: 1.0}` | Overshoot/playful |

---

## 4. Layer Types

| Type ID | Name | Visual Content | Can Animate Transforms? | Can Edit Content? |
|---|---|---|---|---|
| `2` | **Image** | Raster PNG (base64) | ✅ Yes | Only by swapping entire asset |
| `4` | **Shape** | Vector paths (vertices) | ✅ Yes | ✅ Yes (paths, colors, strokes) |
| `3` | **Null** | None (invisible) | ✅ Yes | N/A (acts as parent anchor) |

---

## 5. Currently Animated Layers (12 total)

### Image Layers (5)
| Layer Name | Canonical Key | Body Part | Animated Properties |
|---|---|---|---|
| `hand` | `hand` | Right Hand | Position (8 kf), Rotation (6 kf) |
| `big face` | `big_face` | Blush/Cheek | Position (3 kf), Rotation (3 kf) |
| `fc` | `face_contour` | Face Outline | Position (3 kf), Rotation (2 kf) |
| `ears 2` | `ear_right` | Right Ear | Rotation (3 kf) |
| `ears` | `ear_left` | Left Ear | Rotation (3 kf) |

### Shape Layers (6)
| Layer Name | Canonical Key | Body Part | Animated Properties |
|---|---|---|---|
| `arm fill Outlines 2` | `arm_fill_left` | Left Arm Fill | Rotation (6 kf) |
| `expressions Outlines 4` | `right_eye` | Right Eye | Scale (2 kf), Rotation (2 kf) |
| `expressions Outlines 3` | `left_eye` | Left Eye | Scale (2 kf), Rotation (2 kf) |
| `expressions Outlines 2` | `mouth` | Mouth | Scale (3 kf), Rotation (3 kf) |
| `side arm Outlines` | `side_arm` | Right Arm | Position (2 kf), Rotation (2 kf) |
| `arm fill Outlines` | `arm_fill_right` | Right Arm Fill | Rotation (6 kf) |

### Null Layer (1)
| Layer Name | Canonical Key | Role | Animated Properties |
|---|---|---|---|
| `body` | `body` | Parent Anchor | Scale (3 kf), Rotation (2 kf) |

---

## 6. Currently Static Layers (16 total)

### Image Layers (6+)
| Layer Name | Canonical Key | Body Part |
|---|---|---|
| `thumb` | `thumb` | Thumb (right hand) |
| `bag sling` | `bag_sling` | Bag Strap |
| `small face` | `small_face` | Blush/Cheek Mark |
| `face` | `face_fill` | Face Fill |
| `fc fill` | `fc_fill` | Face Fill Overlay |
| `fc fill 2` | `fc_fill_2` | Face Fill Overlay 2 |
| `collar` | `collar` | Collar (Clothing) |
| `BG` | `bg` | Background |

### Shape Layers (8)
| Layer Name | Canonical Key | Body Part |
|---|---|---|
| `star line Outlines` | `star_1` | Star Decoration |
| `star line Outlines 2` | `star_2` | Star Decoration |
| `body side stroke Outlines` | `body_side_stroke` | Body Side Outline |
| `arm stroke Outlines 2` | `arm_stroke_left` | Left Arm Outline |
| `expressions Outlines` | `expressions` | Facial Expressions Base |
| `body Outlines` | `body_outlines` | Body Outline |
| `arm stroke Outlines` | `arm_stroke_right` | Right Arm Outline |
| `Shape Layer 1` | `bg_shape` | Background Shape |

> **Note:** Static layers CAN be animated — they simply don't have keyframes yet. Set `"a": 1` and provide a keyframe array to animate any of them.

---

## 7. Shape-Specific Editable Properties (for `type=4` layers only)

| Property | Key | What it controls |
|---|---|---|
| **Path Vertices** | `v`, `i`, `o` in shape paths | Reshape mouth curve, eye shape |
| **Fill Color** | `c` in fill groups (`ty: "fl"`) | Recolor body parts (RGB 0–1) |
| **Stroke Color** | `c` in stroke groups (`ty: "st"`) | Change outline colors |
| **Stroke Width** | `w` in stroke groups | Change outline thickness |

---

## 8. Python API Quick Reference (`LottieModifier`)

### Static Setters
```python
mod.set_static_position(layer, x, y, z=0)
mod.set_static_scale(layer, sx, sy, sz=100)
mod.set_static_rotation(layer, degrees)
mod.set_static_opacity(layer, 0-100)
mod.set_static_anchor(layer, x, y, z=0)
mod.set_static_skew(layer, value)
```

### Animated Setters
```python
mod.set_animated_position(layer, keyframes)
mod.set_animated_scale(layer, keyframes)
mod.set_animated_rotation(layer, keyframes)
mod.set_animated_opacity(layer, keyframes)
```

### Keyframe Format
```python
keyframes = [
    {**EASE_IN_OUT, "s": [value], "t": frame},  # start
    {**EASE_IN_OUT, "s": [value], "t": frame},  # middle
    {"s": [value], "t": frame},                  # end (no easing)
]
```

### Visibility, Colors, Timing
```python
mod.hide_layer(layer)              # hd = true
mod.show_layer(layer)              # hd = false
mod.set_fill_color(layer, r, g, b) # RGB 0-1
mod.set_stroke_color(layer, r, g, b)
mod.set_stroke_width(layer, width)
mod.set_frame_rate(fps)
mod.set_duration(frames)
mod.set_parent(child, parent)
```

### Key Rules
- **Last keyframe** must NOT have easing (`i`/`o`)
- Frame numbers (`t`) must be within `0` to `op` (default: 54)
- Scale = percentages (100 = normal)
- Opacity = 0–100
- Colors = 0.0–1.0 (RGB)
