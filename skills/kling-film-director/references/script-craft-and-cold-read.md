# Atomic Module: Script Craft, Independent Cold Read & Surgical Revision (写 / 判 / 改剧本原子模块)

> **Scope & Design:** Mandatory whenever the user asks to **write a new script, revise a draft, or critique/judge a script** (single short or multi-act series). Stored as one self-contained atomic file so it can be upgraded or swapped cleanly without touching the rest of the workflow. If the user supplies a **locked final script** and explicitly asks to go straight to video prompts, preserve it verbatim (**Specificity Gate**) and offer a cold read only as a light optional check.

---

## 1. Writing for the intended experience

Read [创作分流与多样性](./creative-range.md). Follow locked user material. For Chinese review use natural Chinese. Translate only when needed after review.

For dramatic writing, make motivations, changes of leverage and consequences legible in the chosen form. Let behavior demonstrate rules where useful. Dialogue may argue, mislead, teach or joke. Plant decisive tools before reliance on them. Check reach, occupied hands, sightlines, screen direction and spatial continuity. Choose ending duration by performance and comprehension. A cut on a laugh, an unresolved stare and a seamless loop require different timing.

For non-narrative and hybrid work use the matching criteria in the reference throughout writing, judging and revision. Do not manufacture a protagonist, climax or explanation for a formal piece.

For narrative shorts, check whether viewers can understand the immediate desire and conflict without deciphering a riddle. If the premise is overloaded, try one observable world rule, tested through action with a visible cost. Respect deliberate complexity. In Chinese review drafts, use idiomatic Chinese throughout, with clear subjects and no unnecessary language mixing. Translate only after review unless requested otherwise.

## 2. Judging Rules: Independent Cold Read (怎么「判」剧本 — 独立冷读)

> **Cold Read ≠ Keyword Consistency Check.** Keyword checks catch *"knees vs. hem"* typos; **Cold Read catches judgment errors** (*"Why is this line here? Did the opening spoil the mystery? Did the rule actually pay off?"*).

### Strict Cold-Read Protocol
1. **Blind Isolation (盲读隔离 — 条件启用独立子 Agent):**
   - **When the host supports subagents (e.g., `invoke_subagent` / Task tool):** MUST spawn a fresh, isolated subagent for the Cold Read and pass it **ONLY the raw script body**—strip away all author intent, outlines, and revision notes so the critic reads completely cold.
   - **When the host has no subagent tool:** Read **ONLY the raw script body** in a dedicated cold-read pass as a first-time viewer, ignoring prior drafting notes.
2. **Dual verdict and density:** Logic PASS/FAIL for causal or formal continuity. Story or viewing experience STRONG/PASS/WEAK against the intended form. Name the specific moment attention changed or stalled. Estimate speech, purposeful silence and expendable footage separately when meaningful. Timing estimates are hypotheses, never scoring thresholds.
   - For dialogue or musical pieces, explicitly estimate spoken/sung share, purposeful nonverbal action and aimless empty shots. If over 70% is genuinely aimless, flag MAJOR and name the lost dramatic opportunities. Do not count purposeful silence as waste or use this diagnostic as a minimum speech quota. Check motivation, visual tension, early spoilers, redundant lines and rushed endings.
3. **Issue severity:** BLOCKER for an impossible action, broken essential relation or unreadable core premise. MAJOR for a meaningful loss of attention, repeated information without development, rushed comprehension or unearned resolution. MINOR for local polish. Cite evidence and effect. Deliberate stillness, ambiguity, repetition, exposition and abrupt cuts are not defects by themselves.

## 3. Revising Rules: Surgical Table + 2nd Cold Read (怎么「改」剧本 — 手术对照 + 防回弹)

Never lazily rewrite the whole script from scratch (which introduces new holes while erasing what worked):
1. **Output a Surgical Revision Table (`| 冷读问题 | 改法 |`)** mapping every `BLOCKER` and `MAJOR` item to its exact surgical edit (keep this table **outside** the clean script body so it never pollutes the next cold read).
2. **Mandatory 2nd Cold Read (二遍冷读防回弹):** After applying edits, run a second blind cold read specifically checking:
   - Did every previous `BLOCKER`/`MAJOR` truly land without regressing?
   - Did the edits accidentally create a **new** consecutive duplicate beat, sound repetition, or pacing squeeze?
3. **Gate to Stage 2/3 Production:** Only advance to final shot breakdown / start-frame assets / video prompts once **`BLOCKER = 0`** and all `MAJOR` items are resolved (or explicitly accepted by the user).
