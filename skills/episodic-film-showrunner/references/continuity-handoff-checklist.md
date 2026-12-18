# Continuity Handoff, Dependency Tiers & QA Sign-Off

## 1. Out-Point -> In-Point Handoff Rules

1. **Avoid Mid-Action Overlap:** Never end Act $N$ with `"character sprints out of frame"` if Act $N+1$ needs `"character prepares to sprint"`. Lock Act $N$'s out-point **before** the transition action, or start Act $N+1$ **after** it lands.
2. **Irreversible State Tracking (Physical + Cognitive + Emotional):**
   - **Wounds / Wardrobe / Restraints:** Once changed in Act $N$'s `out_state`, every downstream act must inherit it and set `updated_reference_required: true`. Track mouth/hands separately.
   - **Props:** Track who holds each weapon/item at the end of every act and where discarded items remain.
   - **Knowledge & Emotion (`knowledge`, `emotion`):** Track who knows what secret (avoid acting surprised twice or reacting prematurely) and the carryover emotional state into frame 1 of Act $N+1$.
3. **Time-of-Day & Acoustic Continuity:** Lighting progresses monotonically unless declared in `offscreen_transition`. Decide explicitly whether Act $N+1$ opens with a `score tail fade` or `silence cut`.

## 2. Dependency-Tiered Parallel Scheduling (`depends`)

| `depends` Shape | Scheduling Rule | Example |
| :--- | :--- | :--- |
| **`frame: true`** | **Strict serial wait** until Act $N$ `selected` + `passed: true` + real tail `frame_hash` verified | Continuous doorway handoff needing Act $N$'s exact ending pixels |
| **`fields: [...]` only (`frame: false`)** | **Parallel allowed** once `in_state` & props/wardrobe lock; verify `fields` + `version` match | Intercut B-plot or time-skip where visual pixels don't join directly |
| **`[]` (Independent)** | **Full parallel** with concurrency cap | Standalone insert or cold open (`low` risk -> 1x; high-density action -> 2x seeds) |

## 3. Candidate Selection & Tamper-Proof Gates

- Never pick a winner blindly: every finalized candidate requires human/multimodal QA inspection (`passed: true` + non-empty `review` covering face, continuity props/wounds, and spoken language/timbre).
- Always run `--mode submit --act <N>` after generating `lint_hash` / `first_frame_sha256` to freeze `input_fingerprint`, then `--mode final --act <N>` after recording `video_hash`, `frame_hash`, and `fingerprint`. Re-selecting an upstream act (`selected: "v2"`) automatically blocks downstream submission until re-bound.
