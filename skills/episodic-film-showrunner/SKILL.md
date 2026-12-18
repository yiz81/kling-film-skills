---
name: episodic-film-showrunner
description: >-
  Orchestrates 3-12 act AI narrative short films for Kling MCP users: defaults to
  the full Kling 4.5 Preview pipeline (1080p/30s member or 480p/10s non-member
  live defaults, 3-45s), conditionally adapts workflow/assets/durations when users
  choose Kling 4.0/4.0 Flash/omni_ref_video, and enforces SHA-256 + MCP billing gates.
  Do NOT use for a single prompt (use kling-director-dsl) or debugging (use kling-shot-debugger).
---

# Episodic Film Showrunner

## Inputs & Outputs
- **Inputs:** Multi-act outline (`3`–`12` acts) + target model (default priority: **`kling-video-v4_5_preview`**) + `interaction_mode` (`one_pass`/`stage_review`/`adaptive`) + `delivery_scope` (`plan_only`/`shot_package`/`final_master`).
- **Outputs:** (1) `Continuity_Bible.json` & `.md`; (2) 3-mode validator report (`plan`/`submit`/`final` + model cap checks); (3) MCP confirmation log + tiered execution delegating to L3, L1, and L4.

## Workflow
1. **Default-Priority & Conditional Model Routing:** Read [kling-mcp-product-contract.md](./references/kling-mcp-product-contract.md).
   - **Default Priority (`kling-video-v4_5_preview`):** If present in `who_am_i` and no other model or `omni`-only feature (`VOICE_ID`/Elements/`video_1`/HDR) is requested, recommend `4.5 Preview` and enable the full pipeline (preserve live `who_am_i` defaults: member `30s/1080p`, non-member `10s/480p`; max `45s`).
   - **Conditional Switch (Other Models):** When the user selects `kling-video-v4_0` (cap `30s`, `5s/10s` heuristic, `1080p`) or `kling-video-v4_0_flash` (cap `20s`, `720p`, no `VOICE_ID`), automatically switch L3 from white collage to **`multi_slot` (`image_1..N`)** and adjust L1 shot budgets/duration limits before linting.
2. **Initialize Bible & Dependency Tiers:** Respect `plan_only` (zero MCP calls). Adapt [continuity_bible_template.json](./assets/continuity_bible_template.json) + [continuity-handoff-checklist.md](./references/continuity-handoff-checklist.md). Keep `frame: true` serial; parallelize `fields`/`[]`.
3. **Enforce MCP Gates:** Never pre-block `4.5 Preview` locally (`AUTH.MembershipNeed` -> Option 1 upgrade / Option 2 live alternative). Pass `direct` execution for lint-locked prompts, reuse UUIDv7 `task_trace_id`, show summary/billing, run `query_membership_and_credits` **last**, get explicit `authorization_ref`, and never auto-retry `outcome_unknown`.
4. **Validate Programmatically (3 Modes + `--strict-mcp`):**
   ```bash
   python3 "<skill-dir>/scripts/validate_continuity.py" --file "<Continuity_Bible.json>" --mode plan
   python3 "<skill-dir>/scripts/validate_continuity.py" --file "<Continuity_Bible.json>" --mode submit --act 1 --strict-mcp
   python3 "<skill-dir>/scripts/validate_continuity.py" --file "<Continuity_Bible.json>" --mode final --act 1 --strict-mcp
   ```
   Verifies model duration/resolution/tool caps, SHA-256 hashes, `generation_id`, QA `review`, and zero signed-URL leaks.
