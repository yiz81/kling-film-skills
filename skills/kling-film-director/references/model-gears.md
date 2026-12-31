# Model Auto-Gears & Kling MCP Product Contract

Always honor the user's explicit model choice first. One sentence switches gears cleanly with zero rule conflicts.

## 1. Three-Gear Automatic Model Switching

| Gear | When Activated | Defaults & Hard Caps | Start-Frame & Input Routing | Shot Pacing Adaptation |
| :--- | :--- | :--- | :--- | :--- |
| **Gear 1 (Default Priority)**<br>`kling-video-v4_5_preview` | Default when available in `who_am_i` and user neither chooses another model nor needs `VOICE_ID`/Elements/`video_1`/HDR | Member: **`30s` / `1080p`**<br>Non-member: **`10s` / `480p`**<br>Cap: `3–45s` (`1080p`/`480p`) | `first_image` mandatory on I2V (`tail_image` alone unsupported); use `1888×1072` collage **only** for 2–4 character opening; serial tail frame for continuations | Full 5-block DSL. Choose shot count by what must be seen or heard, including continuous takes. Supports `480p` trial -> `draft_to_final_video` (`1080p`) |
| **Gear 2 (Omni / Multi-Ref)**<br>`kling-video-v4_0` or other omni models | User asks for 4.0 / omni / multi-ref, or provides multi-image + `video_1` + custom/user `VOICE_ID` + Elements + HDR | Heuristic `5s`/`10s` when unspecified; **`1080p`**<br>Cap: `3–30s` | **Disable white-backed collage & collage-discard prose!** Upload clean separate files: `image_1` = clear lead/product anchor, `image_2+` = others, `video_1`, custom-sculpted (`voice_design` -> `voice_create`) or user-supplied `VOICE_ID`, Elements, or `keyframe_*` | Tighten multi-ref segments to **`<=16s` (`<=4` cuts, `>=3.5s/shot`)** or split narrative into `8–15s` linked acts |
| **Gear 3 (Fast / Budget)**<br>`kling-video-v4_0_flash` | User prioritizes speed or lowest credit cost | Heuristic `5s`/`10s`; **`720p` cap**<br>Cap: `3–20s` | I2V: single `first_image` only (no `tail_image`); omni: multi-image/video/Element (**no `VOICE_ID`**) | Lock `720p`; keep `5–20s` (`1–6` cuts); use descriptive 6-dim text `VOICE LOCK` |

- **Never override** a `4.5 Preview` member's `30s/1080p` default with `5s/10s`, and **never force** `1080p/30s` onto a non-member whose live `who_am_i` default is `480p/10s`. Never locally pre-block `4.5 Preview` just because `query_membership_and_credits` shows a non-member.

## 2. Universal Hard-Stop Gate & Kling MCP Execution Rules
- **Applies to ALL Hosts (Kling MCP, MiniMax Design, CLI, Web):** Never invoke any image, video, audio, or voice-sculpting generation tool (`voice_design`, `voice_clone`, `voice_create`, etc.) until you have paused in a dedicated confirmation turn presenting **(1) Model/Gear, (2) Exact Input Assets (including rebuilt tail-frame collage if applicable), (3) Complete Prompt (or Voice Design Recipe + 10s Audition Line), and (4) Duration/Resolution/Count**, AND the user has replied with an explicit submit command (`提交` / `生成` / `试音` / `开抽` / `跑吧` / `submit` / `run`). Conversational confirmations (`好` / `可以` / `继续下一幕` / `按这个思路`) only advance planning/scripting/asset prep—never start generating.
- **Prompt-Only Boundary:** If the user only asks for ideas, storyboard, or prompts (or no Kling MCP is connected), deliver clean text and stop—**never** call `who_am_i`, `query_membership_and_credits`, or `file_upload`.
- **Direct Execution Handoff:** When submitting a finished prompt via Kling's official MCP plugin (`kling-ai`), declare **`direct` execution** so the compiled script is preserved verbatim without being overwritten by generic templates.
- **Pre-Submit Sequence:**
  1. Verify live `tools/list` and `who_am_i.availableModels`. Upload local media via `file_upload`. Reuse one UUIDv7 `taskTraceId` per objective (note: not an idempotency key).
  2. Present plain-language summary: model, resolution, duration, ratio, output count, reference roles, and billing disclosures (e.g., `omni_ref_video` bills by input video + output duration; never invent exact credit quotes).
  3. Call `query_membership_and_credits` **last and never in parallel**. Submit **once** only after explicit user approval and verified positive balance.
- **Failure & Account-Tier Recovery:**
  - `AUTH.MembershipNeed` / tier limit: never silently downgrade, re-login, switch regions, auto-retry, or call `feedback`. Explain the limit and offer **Option 1** (upgrade membership via official Kling URL) or **Option 2** (proceed with live-supported `480p/10s` or `v4_0`/`v4_0_flash` after user confirmation).
  - `outcome_unknown` (timeout/no confirmed `generationId`): **never auto-retry**—report unknown billing/task state and pause.
  - Privacy: never ask for API keys/cookies and never write signed URLs or upload tickets into logs or files.
  - MCP App UI: if the host mounts a generation card, let the card handle polling; do not spam `query_tasks` or duplicate links.
