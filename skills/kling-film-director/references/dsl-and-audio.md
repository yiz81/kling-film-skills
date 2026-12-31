# 5-Block Director DSL, Lens Grammar & Physical Timing (分镜 DSL 编译器专家)

> **Single-Responsibility Boundary:** This module owns the **5-block English DSL structure, lens grammar, paired-frame arrival, over-cap splitting, and subtitle hygiene**. For spoken voice / dialects / 6-dim `VOICE LOCK`, read [voice-and-dialect.md](./voice-and-dialect.md); for 4-layer soundscape / Foley / room acoustics, read [sound-and-voice.md](./sound-and-voice.md).

Write the final executable prompt in **clean English** (keeping spoken dialogue in its **original native language script**). Never leak model IDs (`kling-video-v4_5_preview`), resolutions (`1080p`), or billing instructions into the prompt prose.

For pure motion, describe the perceptual change in [INTENT], use PERFORMANCE LOGIC for material or graphic behavior and [ACT] for visible change. A fixed frame is valid. Omit speech locks if no one speaks. In [EXECUTION] label visible copy as Title: “…” or On-screen text: “…” and spoken words as Dialogue: “…” on separate cues. For explicit silence set AUDIO MASTERING to all layers off and use [SILENCE] in the audio slot. Do not infer silence from the absence of speech alone.

## 1. Five-Block Structure (See [sample-45s-neonoir.txt](../examples/sample-45s-neonoir.txt))
1. **`[INTENT]`**: For drama, one sentence stating the dramatic turn, audience discovery order, and restraint rule.
2. **`[LOGIC]`**: Invariant laws (`START FRAME INTERPRETATION`, `SPATIAL CONTINUITY`, `PROP AND STATE CONTINUITY`, `PERFORMANCE LOGIC`, `EDITING LOGIC`, `SPOKEN LANGUAGE LOCK`, `<ROLE> VOICE LOCK`, `AUDIO MASTERING`, `CAMERA MOTIVATION`).
   - *Gear 2 (`omni_ref_video`) reminder:* Omit white-background collage guards; map `image_1..N` roles cleanly instead.
3. **`[AESTHETIC]`**: Medium, lens grammar (`35mm` geography, `50mm` blocking, `75mm` reactions, `100mm` eye/hand inserts), palette, motivated lighting, explicit `INDOORS` vs `OUTDOORS` enclosure, per-role visual anchors, sound texture.
4. **`[OPENING]`**: Exact frame-1 truth aligned strictly with the start frame (never contradict visible characters).
5. **`[EXECUTION]`**: Chronological beats using `[CAM] ... -> [STATE IN] ... -> [BLOCK] ... -> [ACT] ... -> [AUDIO/VFX/ENV/TRANS] ...`. Tag intentional minimalist stillness with `[HOLD]` or `[SILENCE]` so pacing breathes without padding fluff.

## 2. Physical Timing & Subtitle Hygiene
- **Paired-Frame Arrival (`first_image` + `tail_image`):** Explicitly reserve final beats to physically reach `tail_image`'s pose/framing so the subject never teleports into the last frame.
- **Over-Cap Split (`>45s` on 4.5, `>30s` on 4.0, `>20s` on Flash):** Split at a motivated pause or occlusion (e.g., `60s -> 30s + 30s`), carry the outgoing **`exit pose`** into the next clip, keep global time ranges in the plan, and reset local timestamps (`0..dur`) per prompt.
- **Subtitles:** Never add unrequested captions. Short titles (`<=6` Chinese chars or `<=3` English words) can render natively once; for spoken dialogue requiring subtitles later, include `no burned-in subtitles, clean frame` to prevent double captions.
