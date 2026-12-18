---
name: collage-startframe-builder
description: >-
  Default-priority 1888x1072 multi-panel collage & tail-frame builder for Kling
  4.5 Preview (single first_image slot), with conditional multi-slot/keyframe
  bypass when switching to Kling 4.0 omni_ref_video or 4.0 Flash. Do NOT use to
  slice character turnarounds into Kling Elements (use aigc-asset-extractor).
---

# Collage Start-Frame Builder

## Conditional Routing (Default `4.5 Preview` vs Other Models)
1. **Default Priority — `kling-video-v4_5_preview` (`image_to_video`, `first_image` required):**
   - **Continuous action (`frame: true`):** Extract verified tail/keyframe from prior act's **`selected`** video (shift cut earlier if motion-blurred/occluded) -> bind directly as `first_image`.
   - **Introducing 2–4 characters on frame 1:** Run the `1888×1072` asymmetric collage pipeline below -> upload via `file_upload` -> bind `first_image`, and sync panel layout with `kling-director-dsl`.
2. **Conditional Switch — `kling-video-v4_0` / `4.0 Flash` (`omni_ref_video` / `keyframe_*`):**
   - **Do NOT build white-backed collages** unless user explicitly asks for fast collage testing. Upload clean separate portraits/scenes/objects directly to `file_upload` -> `image_1..10` (`image_1` = clear front-face/full-body lead or whole product) or `keyframe_*` (4.0 I2V), and pass `--start-frame multi_slot` to `kling-director-dsl` (no white-background discard prose).
3. *Cloud / No-Pillow fallback:* Route directly to tail-frame `first_image` or `omni_ref_video` `image_1..N`.

## Inputs & Outputs
- **Inputs:** Target model (`kling-video-v4_5_preview` default) + cast/state + opening scene (or local image paths).
- **Outputs:** (1) `1888×1072` PNG + `output_sha256` via [compose_collage.py](./scripts/compose_collage.py) (for `4.5 Preview`) OR multi-slot asset binding map (for `4.0`/`omni`); (2) Matching `[LOGIC]`/`[OPENING]` blocks.

## Workflow
1. **Read layout rules:** [layout-and-state-evolution.md](./references/layout-and-state-evolution.md). Keep `strictly INDOORS` vs `OUTDOORS` explicit; never use disconnected scenes for `Act > 1` serial continuation.
2. **Compose PNG (Collage branch only):**
   ```bash
   python3 "<skill-dir>/scripts/compose_collage.py" --spec "<layout_spec.json>" --out "<collage.png>"
   ```
   Verify `1888×1072` dimensions, zero text labels inside panels, and do not log signed upload URLs.
3. **Sync Prompts:** For collage branch, add white-background discard rules + note **Chinese** PE zoom-in caveat (`1–2s` post head-trim or re-roll); for `multi_slot` branch, map `image_1..N` roles cleanly with zero collage boilerplate.
