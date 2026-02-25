# Layer Animation Report

Both **Image** and **Shape** layers can have animations. The animation happens via **transform properties** (Position, Rotation, Scale keyframes), not by the layer type itself. The shape paths and image content themselves are static — it's the transforms that cause the movement.

## Image Layers (type=2) — 11 total

### Animated (5)

| Layer Name | Body Part | Animated Properties |
|---|---|---|
| `hand` | Right Hand | Position (8 kf), Rotation (6 kf) |
| `big face` | Blush / Cheek Mark | Position (3 kf), Rotation (3 kf) |
| `fc` | Face Outline/Contour | Position (3 kf), Rotation (2 kf) |
| `ears 2` | Right Ear | Rotation (3 kf) |
| `ears` | Left Ear | Rotation (3 kf) |

### Static (6)

| Layer Name | Body Part |
|---|---|
| `thumb` | Thumb (right hand) |
| `bag sling` | Bag Strap |
| `small face` | Blush / Cheek Mark |
| `face` | Face Fill |
| `fc fill` / `fc fill 2` | Face Fill Overlays |
| `collar` | Collar (Clothing) |
| `BG` | Background |

---

## Shape Layers (type=4) — 16 total

### Animated (6)

| Layer Name | Body Part | Animated Properties |
|---|---|---|
| `arm fill Outlines 2` | Left Arm Fill | Rotation (6 kf) |
| `expressions Outlines 4` | Right Eye | Scale (2 kf), Rotation (2 kf) |
| `expressions Outlines 3` | Left Eye | Scale (2 kf), Rotation (2 kf) |
| `expressions Outlines 2` | Mouth | Scale (3 kf), Rotation (3 kf) |
| `side arm Outlines` | Right Arm | Position (2 kf), Rotation (2 kf) |
| `arm fill Outlines` | Right Arm Fill | Rotation (6 kf) |

### Static (8)

| Layer Name | Body Part |
|---|---|
| `star line Outlines` | Star Decoration |
| `star line Outlines 2` | Star Decoration |
| `body side stroke Outlines` | Body Side Outline |
| `arm stroke Outlines 2` | Left Arm Outline |
| `expressions Outlines` | Facial Expressions Base |
| `body Outlines` | Body Outline |
| `arm stroke Outlines` | Right Arm Outline |
| `Shape Layer 1` | Background Shape |

---

## Null Layer (type=3) — 1 total

| Layer Name | Body Part | Animated Properties |
|---|---|---|
| `body` | Body Anchor/Parent | Scale (3 kf), Rotation (2 kf) |

> This acts as a parent anchor for other body layers.

---

## Summary

- **Total layers:** 28
- **Animated:** 12 (5 Image + 6 Shape + 1 Null)
- **Static:** 16 (6 Image + 8 Shape)
- **Animation types used:** Position, Rotation, Scale (via keyframes)
