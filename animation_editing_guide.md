# Ways to Edit & Animate Your Lottie Character

A comprehensive guide to all the ways you can modify `Untitled file.json` to create custom animations and expressions.

---

## 1. Transform Properties

Modify the `ks` (keyframe settings) on each layer — can be **static** (fixed value) or **animated** (keyframed over time):

| Property | Key | What it does | Example |
|---|---|---|---|
| **Position** | `p` | Move a layer (x, y) | Slide hand up/down, shift face |
| **Scale** | `s` | Resize a layer (sx, sy) | Squish eyes for blink, grow/shrink body |
| **Rotation** | `r` | Rotate a layer (degrees) | Tilt ears, wave arm, head tilt |
| **Opacity** | `o` | Show/hide a layer (0–100) | Hide stars, fade blush in/out |
| **Anchor Point** | `a` | Set the pivot point for rotation | Change where an arm rotates from |
| **Skew** | `sk` | Slant/distort a layer | Add wind effect to hair |

---

## 2. Visibility / Layer Toggling

- Set `"hd": true` on any layer to **hide** it completely
- Set opacity to 0 for a fade-out effect
- Useful for: hiding accessories, toggling expressions, showing/hiding elements per emotion

---

## 3. Timing & Speed Control

| Edit | How |
|---|---|
| **Change frame rate** | Modify top-level `"fr"` (currently 24 fps) |
| **Change duration** | Modify `"op"` (out point, currently 54 frames) |
| **Shift keyframe timing** | Change `"t"` values in keyframes to speed up/slow down |
| **Loop behavior** | Adjust `"ip"` and `"op"` for loop range |

---

## 4. Shape Editing (for Shape layers — type 4)

12 shape layers exist (eyes, mouth, arms, body outlines, stars). You can:

- **Modify path vertices** (`"v"`, `"i"`, `"o"` in shape paths) — reshape the mouth curve, eye shape
- **Change fill colors** — edit `"c"` in fill groups to recolor body parts
- **Change stroke width/color** — modify outlines
- **Add new shapes** — add circles, rectangles, or custom paths

---

## 5. Color Changes

- **Shape fills/strokes**: Edit the `"c"` (color) property in shape groups
- **Image tinting**: Overlay shapes or adjust opacity (can't directly recolor images)
- Useful for: skin tone, clothing color, background color

---

## 6. Parenting & Hierarchy

- Layers have a `"parent"` property linking them to other layers
- Moving a parent layer moves all its children
- Useful for: making the entire body sway (all parts follow the `body` null layer)

---

## 7. Expression/Emotion Swapping

Combine multiple modifications to create distinct emotional states:

| Emotion | Stars | Blush | Eyes | Mouth | Hand | Body | Ears |
|---|---|---|---|---|---|---|---|
| 😊 Happy | ✅ Visible | ✅ Visible | Wide open | Open smile | Waving up | Bouncy | Perky |
| 😢 Sad | ❌ Hidden | ❌ Hidden | Half-closed | Flat dash | Lowered | Slow sway | Droopy |
| 😠 Angry | ❌ Hidden | ❌ Red tint | Narrow/tilted | Frown | Fist | Tense | Flat |
| 😲 Surprised | ✅ Bigger | ✅ Visible | Wide/scaled up | Wide open | Up high | Jump | Up |
| 😴 Sleepy | ❌ Hidden | ❌ Hidden | Closed (Y→0) | Flat | Down | No motion | Droopy |

---

## 8. Asset Swapping

- The 11 **image assets** (hand, face, ears, etc.) are stored as base64 PNG data in `"p"` field
- You can **replace** these images with different ones to completely change the character's look
- Useful for: costume changes, different character skins

---

## 9. Adding New Layers

- Inject entirely new layers (shapes, images) into the composition
- Useful for: adding speech bubbles, thought clouds, props, new accessories

---

## 10. Easing / Motion Curves

- Each keyframe has `"i"` (in tangent) and `"o"` (out tangent) for Bézier easing
- `{x: 0.167, y: 0.167}` = linear-ish
- Adjust curves to make motion **snappy**, **bouncy**, or **sluggish**

---

## Most Practical Methods for This Character

1. **Transform animations** (Position, Scale, Rotation, Opacity) — easiest, most impactful
2. **Visibility toggling** — for emotion states (stars, blush on/off)
3. **Shape path editing** — for expression changes (mouth curves, eye shapes)
4. **Timing adjustments** — for mood (fast = excited, slow = sad)
5. **Color changes** — for variations (angry red tint, sleepy muted colors)
6. **Combine all above** into **emotion presets** — like the sad state
