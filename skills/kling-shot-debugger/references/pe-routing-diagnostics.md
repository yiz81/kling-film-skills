# PE Routing, Retry & Class D Stop-Loss Diagnostics

Observations from real long-shot generation logs:

## 1. Evidence-Only Rule for PE Routing
- **Do NOT guess `student` vs. `teacher` PE routing** from a vague symptom alone. Only diagnose PE rewrite variance when the user supplies actual `recaptioner` / rewritten PE text or explicit collage-narration evidence.
- When `recaptioner` PE text *is* present and narrates `<Image_1>` literally as a white-backed collage (`1.2s–4.6s` zoom-in into a panel):
  - If `[LOGIC] START FRAME INTERPRETATION` already includes `Never display or animate the white portrait/studio backgrounds` + `immediately transition into live cinematic motion` / `Hard cut`, **do not endlessly rewrite the prompt** — treat as **Class A** (run **2x concurrent seeds**) or switch to a clean full-bleed single-panel start frame (**Class C**).

## 2. Duration Budget & Information Pressure
- **`15s` with >6 cuts or multi-beat emotional reversal:** Causes rushed facial morphs and dropped props. Expand to `25s` or split into two scenes (**Class D**) rather than piling on negative verbs.
- **`45s` with fast action + music sync + complex physics:** High variance across seeds. Once all state locks and 6-dim voice locks pass lint, hold the prompt steady for **2x concurrent seeds** before modifying prose.

## 3. Start-Frame Contradiction Check (**Class C**)
- Verify every character visible in the start frame is accounted for in `[OPENING]` and `[EXECUTION]`. Demanding `"off-screen"` for a visibly drawn character creates an instant frame-1 contradiction.

## 4. When to Trigger **Class D (Stop-Loss)**
Stop patching and return to **`kling-director-dsl` (L1)** whenever any of these hold:
1. Two consecutive **Class B** patches on the same `[CAM]` shot failed to resolve the defect or introduced regression in adjacent shots.
2. One beat demands mutually fighting physics/camera goals (e.g., rapid whip-pan + precise micro-text legibility + complex multi-hand object transfer in `<2s`).
3. Scene density or endpoint capability exceeds single-generation fidelity -> split into smaller acts/shots or switch from single-collage `4.5 Preview` start frame to `omni_ref_video` (`multi_slot`) / Elements mode.

## 5. MCP Retry, Draft-Upgrade & Edit Boundaries
- **No Auto-Retry:** Every failed, rejected (`AUTH.MembershipNeed`), or timed-out render consumes user attention or credits; never resubmit automatically. If no `generationId` returned (`outcome_unknown`), report unknown state and stop until verified via task status or user decision.
- **480p Draft -> 1080p Upgrade (`draft_to_final_video`):** When diagnosing a `480p` draft whose choreography and audio pass inspection, run `query_tasks` to verify `canUpscaleFinal=true`, unexpired `sampleInfo`, and latest `workRef`, obtain fresh approval + balance check, and call `draft_to_final_video` (`model: "kling-video-v4_5_preview"`, `source_work = workRef`, omit `prompt` and `inputs`).
- **Video Edit Caps (`omni_ref_video`):** `kling-video-v4_0` video edits via `video_1` require `works[].url` (never `workRef`), `1080p` (`480p` drafts must upscale first), `3–30s`, and short edge `>= 700px`.
