# DSL Schema, Lens Grammar & Genre Presets

## 1. Block Skeleton
- `[INTENT]`: Single-sentence dramatic turn + audience discovery order + restraint rule.
- `[LOGIC]`: `KEY: rule` invariants (`START FRAME INTERPRETATION`, `ON-SCREEN CHARACTERS`, `SPATIAL CONTINUITY`, `PROP AND STATE CONTINUITY`, `PERFORMANCE LOGIC`, `EDITING LOGIC`, `SPOKEN LANGUAGE LOCK`, `<ROLE> VOICE LOCK`, `AUDIO MASTERING`, `CAMERA MOTIVATION`).
- `[AESTHETIC]`: `Medium`, `Lens grammar`, `Palette`, `Lighting`, `Environment`, per-role visual anchors, `Props/State`, `Sound texture`.
- `[OPENING]`: Frame-1 exact state + explicit `INDOORS` / `OUTDOORS` enclosure.
- `[EXECUTION]`: `[CAM] ... -> [STATE IN] ... -> [BLOCK] ... -> [ACT] ... -> [AUDIO/VFX/ENV/TRANS] ...` (5 layers/shot: optics/DOF, body weight/hands, micro-expression, prop/material physics, spatial acoustics).
- **Minimalist / Contemplative Holds:** When a beat relies on stillness, negative space, or quiet observation (e.g., static wide shot with a tiny behavioral pause), append `[HOLD]` or `[SILENCE]` inside `[CAM]` / `[AUDIO/VFX/ENV/TRANS]` so the linter exempts it from dense-action length warnings without padding fluff.

## 2. Focal-Length Grammar
| Lens | Role | Typical Framing |
| :--- | :--- | :--- |
| **35mm** | Geography, axis setup, scale | `EWS`, `WS`, `POV` |
| **50mm** | Blocking, two-shots, tracking | `WS`, `MS`, `TWO-SHOT` |
| **75mm** | Reactions, OTS, compressed pursuit | `MCU`, `OTS`, `LONG-LENS` |
| **100mm** | Eye shifts, hands, tactile inserts | `CU`, `ECU`, `INSERT` |

*Subjective optics (use sparingly):* `SnorriCam` (locked to torso), `Dolly-Zoom`, `270-degree shutter` (reset to `180-degree` afterward); always add `PERCEPTION RULE: physical environment never warps`.

## 3. Genre Presets (Pick & Adapt; Never Hardcode One Genre)
| Preset | Medium / Optics | Palette & Lighting |
| :--- | :--- | :--- |
| **Cold Naturalism** | Alexa Mini LF, Panavision anamorphic, 2.39:1, 24fps, 35mm grain | Desaturated cyan/pine shadows, charcoal blacks, single warm practical accent; diffuse overcast or twilight |
| **Neo-Noir / Sci-Fi** | Large-format anamorphic, crisp wet speculars, subtle halation | Obsidian shadows, sodium-amber & cyan neon bounce, cool rain highlights; motivated practicals |
| **Warm Drama / Romance** | 35mm spherical prime (Cooke/Zeiss), 1.85:1/2.39:1, soft roll-off | Warm skin tones, muted earth fabrics, golden-hour or soft directional window key |
| **Period / Historical** | 65mm vintage glass feel, gentle halation, 24fps | Aged parchment, indigo/ochre textiles, soot; motivated sun shafts or practical candle/firelight |
| **Stylized / Animation** | Stylized CG/2D lighting, controlled rim separation, 24fps | Expressive color script contrast, clean silhouette readability, stylized motion arcs |


## 4. Model Scope, Conditional Budgets & Subtitle Hygiene (MCP Product Rules)
- Keep `[INTENT]..[EXECUTION]` strictly visual and acoustic: never write model IDs (`kling-video-v4_5_preview`), `1080p`/`720p`, or credit instructions into prompt prose.
- **Model timing & defaults split:**
  - `kling-video-v4_5_preview` (Default Priority): preserve account `who_am_i` default (**member `30s` / `1080p`**; **non-member `10s` / `480p`**; range `3–45s`). Full `14–21` shots at `45s` or `8–14` shots at `30s` fit cleanly.
  - **Paired-Frame Arrival Budget (`first_image` + `tail_image`):** When both first and tail frames are provided, explicitly reserve final beats to physically arrive at `tail_image`'s pose/framing so the subject never teleports into the end frame.
  - **Over-Cap Split & Dual Timestamps:** When requested duration exceeds the active model cap (e.g., `60s` on `4.5 Preview` -> `30s + 30s`), split at a motivated pause or occlusion, carry the outgoing **`exit pose`** into the next segment's `[OPENING]`/`in_state`, keep global time ranges in `Continuity_Bible.json`, and reset local timestamps (`0..dur`) inside each segment prompt.
  - `kling-video-v4_0` (`omni_ref_video` / I2V): `5s` (1 action) / `10s` (2 beats) default when unspecified, hard cap `30s`, `1080p`. When using `omni_ref_video` with multi-slot images (`--start-frame multi_slot`), remove collage white-background guards and keep segments `<= 16s` (`<= 4` cuts, `>= 3.5s/shot`) or split narrative into `8–15s` acts.
  - `kling-video-v4_0_flash`: `5s` / `10s` default, hard cap **`20s`**, **`720p` cap**, no `VOICE_ID` binding. Split scenes into `5–20s` (`1–6` cuts).
- **Text & Subtitle Hygiene:** Never emit unrequested captions. Render requested short titles (`<= 6` Chinese chars or `<= 3` English words) natively once; for spoken dialogue requiring burned-in/`.srt` subtitles later, include `no burned-in subtitles, clean frame` so postproduction never produces double captions.
