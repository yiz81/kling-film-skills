---
name: kling-shot-debugger
description: >-
  Diagnoses visual, continuity, audio/timbre, or PE-rewrite defects in generated AI
  videos (or recaptioner outputs) and applies minimal positive "state-lock" diff
  patches, Class D stop-loss routing, 480p-to-1080p draft upgrades, and Kling MCP
  single-attempt re-roll safety. Do NOT use for writing a new scene (use
  kling-director-dsl) or multi-episode scheduling (use episodic-film-showrunner).
---

# Kling Shot Debugger

## Inputs & Outputs
- **Inputs:** Existing prompt + observed defect (keyframes, `recaptioner` PE text, or `query_tasks` metadata); optional start frame or `workRef`.
- **Outputs:** (1) Root-cause class (`A` Seed Re-Roll / `B` Surgical Patch / `C` Asset+Prompt Co-Fix / `D` Stop-Loss -> L1) or `480p -> draft_to_final_video` upgrade; (2) Minimal Diff; (3) Patched **English** prompt + fresh approval checklist.

## Workflow (Diagnose Before Re-Rolling)
1. **Inspect Evidence Only:** Read frames, prompt, and PE text (if supplied). Never guess `student`/`teacher` PE routing without actual PE text.
2. **Load references (one hop):** [six-state-locks.md](./references/six-state-locks.md) and [pe-routing-diagnostics.md](./references/pe-routing-diagnostics.md).
   - *Optional Critic Pack (load for `480p` trial 3-point checks, `1080p` re-checks, or mute-first A/B repairs):* [pack-critic-lens.md](./references/packs/pack-critic-lens.md).
3. **Classify & Act:**
   - **Draft Pass (`480p` -> `1080p`):** If a `480p` preview works cleanly and `query_tasks` shows `canUpscaleFinal=true` (unexpired), recommend `draft_to_final_video` (`source_work = latest workRef`, omit `prompt`/`inputs`) instead of rewriting.
   - **Class A (Seed Re-Roll):** Locks already complete -> hold prompt verbatim (`2x` seeds).
   - **Class B (Surgical Patch):** Add only missing lock(s) in `[LOGIC]` / affected shot.
   - **Class C (Asset + Prompt Co-Fix):** Start frame contradicts `[OPENING]` -> align via L3 or `[LOGIC]`. *(For `omni_ref_video` fixes, verify `1080p`, `<=30s`, short edge `>=700px`.)*
   - **Class D (Stop-Loss -> L1):** >=2 failed patches on same shot or >6 cuts in `15s` -> **stop patching**; return to `kling-director-dsl` to split/restructure.
4. **MCP Billing & Recovery Rule:** Never auto-resubmit after failures, timeouts, `AUTH.MembershipNeed`, or `outcome_unknown` (no confirmed `generationId`). Every retry/upgrade requires fresh explicit user approval + `query_membership_and_credits` before submission.
5. **Optional Lint:** If `kling-director-dsl` is present, re-run `lint_director_prompt.py` with `--conflict-pair`.
