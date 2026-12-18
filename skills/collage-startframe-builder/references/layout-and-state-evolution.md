# Collage Layout Templates & Progressive State Evolution

## 1. Standard 16:9 (`862:485` / `1888×1072`) Layouts

Always place **character turnarounds on pure white** in the upper/left zones and the **live-action opening scene frame** in the lower-center or lower-right zone. Never add text headers (`A`, `B`, `CHAR 1`) that video models might render into the scene.

### Layout A: 2 Characters + 1 Opening Scene (Default)
- **Top-Left (50% W × 45% H):** Character A (Face CU | Half-Body | Full-Body)
- **Top-Right (50% W × 45% H):** Character B (Face CU | Half-Body | Full-Body)
- **Bottom (100% W × 55% H):** Wide or Medium-Wide Opening Scene Keyframe

### Layout B: 3 Characters + 1 Opening Scene
- **Top-Left (50% W × 45% H):** Character A (3 views)
- **Top-Right (50% W × 45% H):** Character B (3 views)
- **Bottom-Left (45% W × 55% H):** Character C (3 views)
- **Bottom-Right (55% W × 55% H):** Opening Scene Keyframe

### Layout C: 4 Characters + 1 Opening Scene
- **4-row / 2×2 upper-left character quadrants** occupying ~55%–60% of canvas area, with **Bottom-Right** reserved for the Opening Scene Keyframe (keep characters inside the opening keyframe legible at >= 450px panel height).

---

## 2. Progressive State Evolution (`Updated Reference`)

Never reuse an outdated character sheet after a permanent visual state change occurs in an earlier scene. Update the affected character panel **before** generating the next scene:
- **Injury / Blood / Mud:** Add persistent scrapes, bruises, dried blood, or mud stains to both the Face CU and Full-Body panels.
- **Restraints / Props:**
  - Gag removed -> update Face CU & Half-Body with bare mouth.
  - Wrists untied -> update Full-Body with free arms/reddened wrist marks.
  - Weapon/Prop handed off -> keep prop only in the current holder's scene panel.

---

## 3. Standard Prompt Anchor Block

```text
[LOGIC]
START FRAME INTERPRETATION: Treat the supplied composite image as the single visual source of truth. <Panel-to-role mapping, e.g., Upper-left defines ROLE_A, upper-right defines ROLE_B, lower-right defines the opening environment, lighting, color science, and exact initial character blocking>. Immediately transition into live cinematic motion without ever displaying, animating, or reproducing the white studio portrait backgrounds or duplicating any character.
```


## 4. When to Bypass Collage (Conditional Multi-Model Rule)
- **Use Collage (`--start-frame multi_panel_collage`):** Default on `kling-video-v4_5_preview` (`image_to_video` allows only 1 `first_image` + optional `tail_image`; no multi-image or Elements).
- **Bypass Collage (`--start-frame multi_slot`):** Whenever routing to **`omni_ref_video` (`kling-video-v4_0` or `kling-video-v4_0_flash`)** or **`kling-video-v4_0` I2V keyframes (`keyframe_*`)**, pass clean separated images directly into `image_1..10` (`image_1` = clear front-face/full-body lead) instead of creating a white-backed collage, and omit Section 3's `"white studio portrait backgrounds"` discard clause.
