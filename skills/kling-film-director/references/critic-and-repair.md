# Universal Shot Critic, State-Lock Repair & Stop-Loss

Applies to **ANY** generated video (`480p`, `1080p`, `720p`, any Kling model) **or** raw prompt vs. platform-rewritten (`recaptioner` PE) text—never restrict diagnosis to `480p` trials.

## 1. Evidence-First Critic Protocol
1. **Lock what already passes first:** Explicitly tell the user which beats, faces, or timings already work and **must not be touched**.
2. **Watch on mute first, check audio separately:** Verify direction, physical causality, and emotional turns on mute; inspect audio separately (verify track/playback before blaming generation; compare spoken onset vs. mouth motion).
3. **Isolate the earliest failing beat:** Sample beginning, turn, and end, then bracket with adjacent frames (report a time range if frames are sparse—never fabricate exact timestamps).
4. **Never guess PE routing without evidence:** Only diagnose `student`/`teacher` PE rewrite variance when the user supplies actual `recaptioner` PE text or clear collage-zoom evidence.

## 2. Four-Class Repair & Stop-Loss (Ranked Priority)
- **Class A — Seed Re-Roll:** Prompt already holds all state locks & 6-dim voice locks -> keep prompt verbatim; recommend 2x seeds.
- **Class B — Surgical State-Lock Patch:** Inject only the missing positive lock into `[LOGIC]` or the earliest failing `[CAM]` beat (never rewrite working shots):
  1. *Frame-1 ongoing action:* `Begins shot already <exact posture/prop> from Frame 1; never show initiating or raising.`
  2. *Anti-rotation lying close-up:* `TILTED FRAME FOLLOWING LYING HEAD ANGLE; face remains sideways/diagonal, never rotate vertical.`
  3. *Push-in bokeh anchor:* `Never drop <ROLE> during push-in; retain silhouette as soft out-of-focus bokeh along frame edge.`
  4. *Camera vs. world isolation:* `Physical environment never warps; disorientation exists strictly via lens/shutter/audio.`
  5. *Camera-discovery vs. staged acting:* `<ROLE> never lifts head to lens; camera drifts laterally around foreground to reveal expression.`
  6. *Restraint & fire-lane conservation:* Keep bound limbs physically constrained and keep line-of-fire clear until foreground exits.
- **Class C — Asset + Prompt Co-Fix:** Start frame contradicts `[OPENING]` (e.g., visible character told to stay `"off-screen"`) -> align start frame or `[LOGIC]`. *(For `omni_ref_video` video edits on `kling-video-v4_0`, verify `works[].url`, `1080p`, `<=30s`, short edge `>=700px`.)*
- **Class D — Stop-Loss (Restructure / Split):** If **>=2 consecutive patches fail** on the same beat or a short clip is overloaded (`>6` cuts in `15s`) -> first strip secondary clutter/VFX; if still broken, **stop stacking locks** and split into smaller acts or switch gears (`4.5 Preview` <-> `4.0 omni_ref_video`).

## 3. Output Format & Optional `480p -> 1080p` Branch
- Always deliver in plain language: **(1) What already passes (untouched)** -> **(2) One root cause & class** -> **(3) Copy-ready patched prompt** -> **(4) Visible pass condition** (e.g., *"sole stays aligned to one floor mark until push-off"*, *"basketball hits foot before teacher speaks"*).
- **Optional Branch — `480p` Trial Upgrade (`draft_to_final_video`):** If a `480p` trial passes **3-point QA** (*first contact*, *midpoint identity*, *final pose*), check `query_tasks` for `canUpscaleFinal=true` and unexpired `sampleInfo`, obtain fresh user approval + balance check, and call `draft_to_final_video` (`source_work = latest workRef`, omit `prompt`/`inputs`). **Always re-inspect after `1080p` generation.**
- **Zero Auto-Retry & Moderation Recovery:** Every retry or upscale requires fresh explicit user approval; stop on `outcome_unknown`. On refunded moderation blocks (`copyright restrictions` / `SENSITIVE_RESULT`), distinguish **wording false-positives** (swap only the trigger phrase without altering plot) vs. **random `draft_to_final_video` `1080p` variance** (report honestly and let the user choose: retry upscale once or re-generate `1080p` directly from the prior tail frame).

## 4. Multi-Act Assembly & Seam Review (合片衔接审核 · 只审不乱剪)
After rough-assembling multi-act clips, **do not force-edit creatively on the user's behalf**—inspect every act boundary and deliver a clean **Seam Review Table** so the user (or their editor/PR workflow) decides what to trim and how:
- **Check 5 Seam Signals at Every Cut:**
  1. *Collage head dirt:* Any residual panel-zoom frames at `24fps` (`f00..fN`) still visible.
  2. *Audio / BGM snap:* Music key/loudness jump or room-tone drop at the cut.
  3. *Double-freeze dead stall:* Act $N$ tail `[HOLD]` + Act $N+1$ static start creating `>3s` frozen staring.
  4. *Static same-shot color/sharpness pop:* Hard cut on an identical static framing exposing micro exposure shift.
  5. *Pose / prop jump:* Visible mismatch between Act $N$ exit and Act $N+1$ entry.
- **Output Format:** `| 切点（如 Act 1→2）| 发现的问题 | 建议处理方向（裁掉前 N 帧 / 切动作或换景别藏切点 / 压原底噪叠统一配乐 / 留给用户决定是否重抽）|`. Always preserve full untrimmed raw clips so the user can adjust freely in Premiere / NLE.
