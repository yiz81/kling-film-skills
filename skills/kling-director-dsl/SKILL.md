---
name: kling-director-dsl
description: >-
  Compiles single-scene story beats into a 5-block directorial DSL prompt
  ([INTENT], [LOGIC], [AESTHETIC], [OPENING], [EXECUTION]) with Kling 4.5 Preview
  default priority (3-45s) and conditional adaptation for Kling 4.0 / 4.0 Flash
  (shot density, duration caps, multi-slot refs vs collage). Do NOT use for MCP
  billing/submission (use kling-ai-generate-video or episodic-film-showrunner)
  or patching a failed render (use kling-shot-debugger).
---

# Kling Director DSL

## Model Routing & Scope Boundary
- **Default Priority (`kling-video-v4_5_preview`):** Recommend and default to `4.5 Preview` when present in `who_am_i` (member default `30s`/`1080p`, cap `45s`; non-member default `10s`/`480p`). Enables the full 5-block DSL + 6-dim text `VOICE LOCK` + single `first_image`/collage workflow.
- **Conditional Switch (Other Models):**
  - `kling-video-v4_0` (`omni_ref_video` / `image_to_video`, `1080p`, cap `30s`, `5s/10s` heuristic): Pass `--start-frame multi_slot`; omit white-background collage guards and hold segments `<=16s` (`<=4` cuts, `>=3.5s/shot`) or `8–15s` per linked act.
  - `kling-video-v4_0_flash` (`720p` cap, cap `20s`, no `VOICE_ID`): Segment `5–20s` (`1–6` cuts); keep text `VOICE LOCK`.
- **Prompt-Only & Prose Cleanliness:** Stop after DSL + Lint on prompt-only requests (zero MCP calls). Preserve locked drafts verbatim (**Specificity Gate**). Never put model IDs, resolutions, or billing flags inside prompt text; declare **`direct` execution** if passing to `kling-ai` MCP.

## Workflow
1. **3-Question Directorial Gate:** Check *Information* (discovery order), *Cognition* (`knowledge` vs surprise), and *Necessity* (`[HOLD]`/`[SILENCE]` beats).
2. **Budget Shots by Model & Align Frame-1:** `4.5 Preview 45s` -> **14–21 shots**; `30s` default -> **8–14 shots**; `20s–25s` -> **1 continuous shot** or 2–6 cuts; `10s–15s` / `4.0 omni` -> **1–4 shots**. Align `[OPENING]` to frame-1 truth.
3. **Lock Language & 6-Dim Voice Timbre (if dialogue exists):** Set `SPOKEN LANGUAGE LOCK` (native dialogue script; no `"X-accented"` when speaking X) and 6-dim `<ROLE> VOICE LOCK` `(1) age/gender/language, (2) pitch/register, (3) timbre texture, (4) cadence/pauses, (5) articulation, (6) volume ceiling`.
4. **Load references (one hop):** [dsl-and-lens-grammar.md](./references/dsl-and-lens-grammar.md), [audio-first-templates.md](./references/audio-first-templates.md), [sample-45s-neonoir.txt](./examples/sample-45s-neonoir.txt).
   - *Optional Atomic Packs (load ONLY when genre/need matches; never override explicit user style):* [pack-directing-thinking.md](./references/packs/pack-directing-thinking.md) (pacing/anti-slop) or [pack-action-choreography.md](./references/packs/pack-action-choreography.md) (combat/chase/stunts).
5. **Draft 5 Blocks (`>= 380` chars/shot; `[HOLD]`/`[SILENCE]` exempt):** `[INTENT]` -> `[LOGIC]` -> `[AESTHETIC]` -> `[OPENING]` -> `[EXECUTION]`.
6. **Lint with `--model` & Capture `lint_hash`:**
   ```bash
   python3 "<skill-dir>/scripts/lint_director_prompt.py" --file "<prompt.txt>" --model <model_id> --duration <sec> --start-frame <clean_scene_frame|multi_panel_collage|multi_slot|text_only>
   ```
   Pass `--conflict-pair "old:new"` after edits. Deliver only when `ok: true`.
