# Start Frames, Conditional Collage & Multi-Act Continuity

## 1. Conditional Start-Frame Strategy (Zero Conflict Between 4.5 and Omni)
- **Gear 1 (`kling-video-v4_5_preview`, single `first_image` slot):**
  1. *Continuous action from prior act (`frame: true`) — **Serial Tail-Frame Gate**:* **NEVER** pre-draw Act $N+1$'s scene before Act $N$'s video is approved. Wait for Act $N$ QA pass -> extract the **actual final clean frame** (never a rough `-1.0s` grab that causes pose jump) -> then choose the exact handoff mode:
     - **Mode A (Direct Tail Frame — Strongly Preferred):** Whenever no new character enters and no wardrobe/injury reference changes, **default to binding the real final frame directly as `first_image`** (delivers `f00` frame-accurate seamless continuity with zero collage-zoom head dirt).
     - **Mode B (Tail-Frame Collage Rebuild):** Use **only** when Act $N+1$ introduces a new character OR a character's injury/wardrobe/prop changed -> rebuild Act $N+1$'s `1888×1072` collage by putting Act $N$'s real final frame in the lower/right opening-scene panel and the updated pure-white character turnarounds in the upper/left panels.
  2. *Fresh opening introducing 2–4 characters on frame 1:* Build an asymmetric **`1888×1072`** collage (character turnarounds on pure white in upper/left zones; full live-action opening scene in lower/right zone; zero text labels inside panels). Add `START FRAME INTERPRETATION` forbidding animating white backgrounds, and mention to the user in Chinese that collage openings may zoom in 1–2s (trim head in post or re-roll).
     - *If local Python + `Pillow` is available:* quietly compose via `scripts/compose_collage.py --spec <spec.json> --out <collage.png>`.
     - *If on web / no `Pillow`:* give a clear layout spec the user can assemble, or suggest switching to Gear 2 (`omni_ref_video`) to pass separate images directly.
- **Gear 2 / 3 (`kling-video-v4_0` / `omni_ref_video` / `keyframe_*`):**
  - **Skip white-backed collages completely.** Upload clean separate assets (`image_1` = clear front-face/full-body lead or whole product; `image_2+` = secondary roles/scenes/close-ups) and omit white-background discard wording in the prompt.
  - *(Note: if the user wants to slice a character sheet into Kling Elements, defer slicing to `aigc-asset-extractor`.)*

## 2. Multi-Act Continuity Rules (3–12 Act Series)
Present a **readable Chinese 《分幕与连戏表》** to the user (optionally backed silently by `assets/continuity_bible_template.json` + `scripts/validate_continuity.py`):
1. **Track 6 Irreversible Character States Across Acts:** `injuries` (wounds/blood persist), `restraints` (track mouth & wrists separately), `wardrobe`, `props_held` (who holds what), `knowledge` (who knows what secret—avoid acting surprised twice), and `emotion` (carryover mood into frame 1), plus `time_of_day`.
2. **Avoid Mid-Action Overlap:** Lock Act $N$'s out-point **before** a doorway/sprint transition, or start Act $N+1$ **after** it lands.
3. **Update References on Visual Change:** Whenever a character gains an injury, removes a restraint, or changes wardrobe, update their reference panel/image before generating the next act.
4. **Dependency-Tiered Scheduling:**
   - **Hard pixel handoff (`frame: true`):** Strictly serial—wait until Act $N$ is approved and its real tail frame is extracted before building Act $N+1$'s start frame.
   - **State-only or independent acts (`fields` / `[]`):** Safe to plan and run in parallel.
   - High-density action/SFX `45s` acts benefit from **2x concurrent seeds** once the prompt is locked (with user approval).
