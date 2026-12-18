# Kling MCP Product Execution & Billing Contract

When delivering `kling-film-skills` to end users running Kling MCP (`kling-ai` / `kling-ai-cn`), creative output alone is insufficient. Every production run **must** enforce the execution, capability, billing, and state-recovery gates below.

## 1. Delivery Scope & Interaction Modes

Always match the user's explicit delivery boundary first (**User instructions override skill defaults**):
- **Prompt-Only / Plan-Only (`plan_only`):** When the user asks only for script, storyboard, DSL, or `Continuity_Bible`, deliver text artifacts and stop. **Never** call `who_am_i`, `query_membership_and_credits`, `file_upload`, or emit unsolicited billing proposals.
- **Specificity Gate:** Preserve locked user prompts verbatim; edit only what the user asks to change.
- **Three Interaction Modes** (record `interaction_mode` in `Continuity_Bible.json`):
  1. **`one_pass`:** User explicitly requests generation with complete assets, duration, and aspect ratio -> run pre-flight internally and pause **only** at required billing/submission confirmations.
  2. **`stage_review`:** Open/exploratory briefs or `"let me review each step"` -> pause at applicable checkpoints (Outline/Bible -> Reference/Collage -> Storyboard/Voice -> Pre-Submit -> Final QA) showing real artifacts and next options; record confirmations as `{gate, artifact_id, version, scope, user_message_ref, decision}` (never self-attest confirmation).
  3. **`adaptive`:** User delegates routine decisions -> execute reversible choices, record assumptions, and ask once only on core identity/story/audio forks.
- **Host Runtime Adaptation:**
  - *Cloud / No-Shell hosts:* Skip local Python/FFmpeg scripts; use native cloud generation (`4.5 Preview` direct / `omni_ref_video` multi-slot `image_1..N`) and deliver segment links + assembly manifest.
  - *MCP App UI hosts:* Let mounted generation cards handle status polling; do not spam duplicate `query_tasks` loops or duplicate links.
  - *Local CLI / IDE hosts:* Run deterministic `lint` / `compose` / `validate` scripts cleanly inside workspace/artifact paths.

## 2. Default-Priority & Conditional Model Routing (`who_am_i` Authority)

1. **Discover First:** Check live `tools/list` and `who_am_i` (`availableModels`, resolution/duration defaults and caps) via Antigravity's native MCP connection. Never locally pre-block `kling-video-v4_5_preview` solely because `query_membership_and_credits` shows a non-member.
2. **Default Priority Rule — `kling-video-v4_5_preview` Enables the Full Pipeline:**
   - When `kling-video-v4_5_preview` exists in live `who_am_i`, the user has **not** specified another model, and the scene does **not** require `VOICE_ID`, Element, reference video (`video_1`), `keyframe_*`, HDR, or separate multi-slot `image_1..N`:
     - **Default & recommend `kling-video-v4_5_preview`** (`text_to_video` or `image_to_video` with mandatory `first_image`).
     - **Activate full default workflow:** `1888×1072` collage (multi-character opening) or serial `selected` tail frame -> full 5-block DSL (`15–45s`, up to `16000` tokens) -> 6-dim text `VOICE LOCK` -> `Continuity_Bible` gates.
     - **Respect exact `who_am_i` defaults & caps:** **Members default to `30s` + `1080p`** (`duration` `3–45s` in 1s steps; `1080p` or `480p` draft); **Non-members default to `10s` + `480p`**. Never override member `30s` default with a `5s/10s` heuristic, and never force `1080p/30s` onto a non-member. For budget/pacing tests, run `480p` first and upgrade approved shots via `draft_to_final_video` (`source_work = latest workRef`, omit `prompt` and `inputs`).
     - **Paired-frame & over-cap physical rules:** With `first_image` + `tail_image`, reserve beats to physically reach `tail_image`; when total story exceeds `45s`, split at a motivated pause/occlusion (`30s + 30s`), carry `exit pose` forward, retain global ranges in the bible, and reset local timestamps per act.
3. **Conditional Adaptation Rule — Switching to Other Models Changes Workflow, Framing & Duration:**
   Do **not** blindly reuse the `4.5 Preview` white-backed collage + 45s script logic when the user chooses another model or requires exclusive omni capabilities. Adapt all three dimensions conditionally:

| Target Model | Default Duration & Resolution | Max Cap | Start-Frame & Input Routing | Prompt & Shot Budget Adaptation |
| :--- | :--- | :--- | :--- | :--- |
| **`kling-video-v4_5_preview`** *(Default Priority)* | Member: **`30s` / `1080p`**; Non-member: **`10s` / `480p`** | `3–45s` | Single `first_image` (required; `1888×1072` collage or tail frame) + optional `tail_image` | Full 5-block DSL (`15–45s`, `14–21` shots at 45s) + white-bg collage guard if collage |
| **`kling-video-v4_0`** (`omni_ref_video` / `image_to_video`) | Heuristic: `5s` (1 action) / `10s` (2 beats) when unspecified; **`1080p`** | `3–30s` | **Skip collage!** Pass separate clean files via `image_1..10` (`image_1` = clear lead/product) + `VOICE_ID` + Elements + `video_1` or `keyframe_*` | Omit collage-discard guards; keep `omni_ref_video` segments `<=16s` (`<=4` cuts, `>=3.5s/shot`) or split into `8–15s` linked acts |
| **`kling-video-v4_0_flash`** | Heuristic: `5s` / `10s` when unspecified; **`720p`** | `3–20s` | `image_to_video`: single `first_image` only (no `tail_image`); `omni_ref_video`: multi-image/video/Element (**no `VOICE_ID`**) | Lock `720p`; keep segments `5–20s` (`1–6` cuts); rely on text `VOICE LOCK` (cannot bind `VOICE_ID`) |

   - *(Note on video modification: use `omni_ref_video` with `kling-video-v4_0` and `video_1` `URL` from `works[].url`, requiring `1080p`, `<=30s`, short edge `>=700px`; `480p` drafts must upgrade first.)*
4. **Account-Tier Refusal (`AUTH.MembershipNeed` / Gradual Rollout):** Never silently downgrade, switch regions, re-login, auto-retry, or call `feedback`. Explain the server limit and present **two clear choices**:
   - **Option 1:** Upgrade membership via official Kling membership URL returned by MCP, then resume in this session.
   - **Option 2:** Proceed using live-supported settings (e.g., `480p`/`10s` on `4.5 Preview` or compatible `kling-video-v4_0` / `kling-video-v4_0_flash`) after explicit user confirmation.
5. **Direct Execution Handoff (Prevent Cross-Skill Overwrite):** When submitting a lint-verified `kling-film-skills` prompt through the Kling MCP plugin (`kling-ai`), explicitly declare **`direct` execution** for the already-compiled prompt/assets so remote `skill_catalog` or generic defaults do not rewrite the compiled script.

## 3. Pre-Submit Confirmation, Billing & Recovery (Zero Auto-Retry)

1. **Privacy & Traceability:** Create one UUIDv7 `taskTraceId` per objective (`taskTraceId` is for tracing, **not** an idempotency key). Upload local images via `file_upload`. Never ask for API keys/tokens/cookies and never write signed URLs or upload tickets into `Continuity_Bible.json` or logs.
2. **Pre-Flight Proposal (Show Before Every Billable Call):** Present tool, canonical `model`, prompt summary (or `source_work` `workRef`), `resolution`, `duration`, `aspect_ratio`, `output_count`, every bound reference slot (`first_image` / `image_N` / `VOICE_ID`), and billing disclosures (e.g., `omni_ref_video` bills by input video + output duration; if no pre-submit cost quote is returned, state actual-deduction terms without inventing credit numbers).
3. **Final Sequential Balance Check:** After all parameter/input checks pass, call `query_membership_and_credits` **last and never in parallel**. Submit **once** only when balance is verified positive and explicit user authorization covers this exact attempt.
4. **Single-Attempt & `outcome_unknown` Rule:**
   - Each authorization covers **one submission attempt only**. Timeout, failure, rejection, or retry requires **fresh explicit user authorization**.
   - Record `generationId` immediately. If a submission leaves no confirmed `generationId`, record `outcome_unknown`, report unknown billing/task state, and **stop** (never auto-retry).
   - On insufficient credits, pause with preserved `taskTraceId` and settings; once the user recharges the same account, refresh `query_membership_and_credits` and continue from the paused stage.

## 4. Delivery Tiers

Explicitly state delivery tier in final output:
- `plan_only`: `Continuity_Bible` + lint-verified prompts only.
- `shot_package`: Verified per-act videos (`generationId`, `video_hash`, `frame_hash`) + QA `review` + assembly instructions.
- `final_master`: Stitched/trimmed final cut with verified `0`-double-caption rule and explicit audio/visual inspection scope (`inspected_av` vs `metadata_only`).
