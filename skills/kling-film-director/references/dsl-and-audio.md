# 5-Block Director DSL, Vocal Timbre & Timing Rules

Write the final executable prompt in **clean English** (keeping spoken dialogue in its **original native language script**). Never leak model IDs (`kling-video-v4_5_preview`), resolutions (`1080p`), or billing instructions into the prompt prose.

## 1. Five-Block Structure (See [sample-45s-neonoir.txt](../examples/sample-45s-neonoir.txt))
1. **`[INTENT]`**: One sentence stating the dramatic turn, audience discovery order, and restraint rule.
2. **`[LOGIC]`**: Invariant laws (`START FRAME INTERPRETATION`, `SPATIAL CONTINUITY`, `PROP AND STATE CONTINUITY`, `PERFORMANCE LOGIC`, `EDITING LOGIC`, `SPOKEN LANGUAGE LOCK`, `<ROLE> VOICE LOCK`, `AUDIO MASTERING`, `CAMERA MOTIVATION`).
   - *Gear 2 (`omni_ref_video`) reminder:* Omit white-background collage guards; map `image_1..N` roles cleanly instead.
3. **`[AESTHETIC]`**: Medium, lens grammar (`35mm` geography, `50mm` blocking, `75mm` reactions, `100mm` eye/hand inserts), palette, motivated lighting, explicit `INDOORS` vs `OUTDOORS` enclosure, per-role visual anchors, sound texture.
4. **`[OPENING]`**: Exact frame-1 truth aligned strictly with the start frame (never contradict visible characters).
5. **`[EXECUTION]`**: Chronological beats using `[CAM] ... -> [STATE IN] ... -> [BLOCK] ... -> [ACT] ... -> [AUDIO/VFX/ENV/TRANS] ...`. Tag intentional minimalist stillness with `[HOLD]` or `[SILENCE]` so pacing breathes without padding fluff.

## 2. Mandatory Language, Custom Voice Sculpting & 4-Layer Audio (Read [voice-and-dialect.md](./voice-and-dialect.md) & [sound-and-voice.md](./sound-and-voice.md))
- **`SPOKEN LANGUAGE LOCK`**: Lock the exact spoken language (`Mandarin Chinese`, `American English`, etc.) and write dialogue in native script. Never write `"Chinese-accented"` when the character speaks Chinese.
- **`<ROLE> VOICE LOCK`** (sculpted from the character's physicality/age/condition/dialect—never lazy preset shortcuts or vague one-liners; copy verbatim from the Stage 2 Voice Bible across all acts):
  `(1) anatomy/age/gender/physical state, (2) pitch & resonance chamber, (3) vocal cord grain/texture, (4) dialect/language & breath groups, (5) articulation quirks, (6) dynamic ceiling & mic distance`.
- **Line-by-Line Vocal Acting:** Write natural spoken phrasing (not textbook prose), anchor physical breath/micro-pauses (`[exhales shakily]`, `...`, `—`), separate multi-speaker registers, declare on-screen vs. off-screen voice, and match vocal acoustics to the physical room (`dry small room`, `concrete reverb`, `wind-buffeted outdoor`).
- **4-Layer Soundscape (`VO > SFX/Foley > AMB/Room Tone > MUS/Silence`):** Bind Foley to exact physical contacts/materials, bridge room tone across cuts via J/L-cuts, start score dry and enter on physical transients, and prefer vacuum silence (`HARD CUT TO BLACK`) over generic trailer stings.

## 3. Physical Timing & Subtitle Hygiene
- **Paired-Frame Arrival (`first_image` + `tail_image`):** Explicitly reserve final beats to physically reach `tail_image`'s pose/framing so the subject never teleports into the last frame.
- **Over-Cap Split (`>45s` on 4.5, `>30s` on 4.0, `>20s` on Flash):** Split at a motivated pause or occlusion (e.g., `60s -> 30s + 30s`), carry the outgoing **`exit pose`** into the next clip, keep global time ranges in the plan, and reset local timestamps (`0..dur`) per prompt.
- **Subtitles:** Never add unrequested captions. Short titles (`<=6` Chinese chars or `<=3` English words) can render natively once; for spoken dialogue requiring subtitles later, include `no burned-in subtitles, clean frame` to prevent double captions.
