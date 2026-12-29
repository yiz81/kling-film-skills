# Atomic Module: Script Craft, Independent Cold Read & Surgical Revision (写 / 判 / 改剧本原子模块)

> **Scope & Design:** Mandatory whenever the user asks to **write a new script, revise a draft, or critique/judge a script** (single short or multi-act series). Stored as one self-contained atomic file so it can be upgraded or swapped cleanly without touching the rest of the workflow. If the user supplies a **locked final script** and explicitly asks to go straight to video prompts, preserve it verbatim (**Specificity Gate**) and offer a cold read only as a light optional check.

---

## 1. Writing Rules (怎么「写」出能拍、有张力的好剧本)

1. **Human Desire & One Hard World Rule (正常人愿望 + 唯一硬规则):**
   Ground every story in an immediately relatable human desire and conflict—**never hide behind abstract riddles or cryptic metaphors that leave viewers confused**. Establish at most **one** concrete, visually observable rule that gets **tested on screen and delivers an immediate cost**.
2. **Review Language Lock (审阅语言锁定):**
   Keep user-facing Chinese review drafts **100% pure Chinese** (zero awkward Chinese-English mixing, zero subjectless machine-translated lines). Only translate to the target spoken language after the Chinese draft passes cold read.
2. **Deliver Rules by Action, Never Dialogue (动作交付规则，严禁对白说破):**
   - Never let characters explain world rules aloud. Translate every rule into visible physical progression (e.g., instead of *"the stone door opens when sunset hits the crack"*, write *"the slit of light narrows by one finger... narrows to a hair-line, and the stone door slides open"*).
   - **No Opening 60s Over-Explanation:** Never let voiceover explain what the visuals are already teasing. Let the audience *see* the anomaly first, then drop the revealing line only at the discovery beat.
3. **Plant Every Payoff Prop in Scene 1 (道具前置埋伏):**
   Any prop or mechanism used in the climax (a packed trunk, twin hairpins, an unpolished bronze tile) must appear naturally in Scene 1—never conjure it out of thin air right when needed.
4. **Physical, Spatial & Handedness Truth (物理、空间与惯用手自洽):**
   - One hand cannot do two conflicting jobs in the same beat (e.g., lifting a skirt hem while also embracing an empty space).
   - Reflections, sightlines, and lighting decay direction must match exact character orientation (facing away from a bronze door reflects the *back*, never the face).
5. **Protect the Climax Payoff & Ending Breath (保护高潮收束词 + 末拍余韵):**
   - Reserve the film's defining payoff verb/image (e.g., *"lanterns bowing low"*) for the climax—never waste it earlier on a lesser beat.
   - Give the final beat **6–7 seconds** of breathing room so the emotional landing never feels rushed.

---

## 2. Judging Rules: Independent Cold Read (怎么「判」剧本 — 独立冷读)

> **Cold Read ≠ Keyword Consistency Check.** Keyword checks catch *"knees vs. hem"* typos; **Cold Read catches judgment errors** (*"Why is this line here? Did the opening spoil the mystery? Did the rule actually pay off?"*).

### Strict Cold-Read Protocol
1. **Blind Isolation (盲读隔离 — 条件启用独立子 Agent):**
   - **When the host supports subagents (e.g., `invoke_subagent` / Task tool):** MUST spawn a fresh, isolated subagent for the Cold Read and pass it **ONLY the raw script body**—strip away all author intent, outlines, and revision notes so the critic reads completely cold.
   - **When the host has no subagent tool:** Read **ONLY the raw script body** in a dedicated cold-read pass as a first-time viewer, ignoring prior drafting notes.
2. **Dual Verdict + Density Check (双维度判定 + 密度核查):**
   - **Logic (`PASS` / `FAIL`):** Are causality, spatial orientation, prop planting, and rule-testing airtight?
   - **Story (`STRONG` / `PASS` / `WEAK`):** Is the human motivation immediately clear (no cryptic riddle-craft), and is tension earned visually without early spoilage, redundant lines, or rushed endings?
   - **Dialogue / Empty-Shot Density:** Explicitly report approximate spoken/sung share vs. silent/empty-shot share (flag as `MAJOR` if a dialogue/musical piece drifts into `>70%` aimless empty shots).
3. **Three-Tier Issue List (三级问题单 — 只诊断、先不乱重写):**
   - **`BLOCKER` (Must fix before production):** Contradictory world rule, broken climax beat, missing character motivation, unworkable physical action.
   - **`MAJOR` (Serious craft flaw):**
     - World rule delivered via dialogue instead of visible action;
     - Established rule broken/voided at climax with nobody noticing (zero cost delivered);
     - Payoff prop introduced only at the moment of use;
     - Opening VO/dialogue spoils what the visuals are teasing;
     - Two beats say the exact same thematic point twice;
     - One symbol/door/object carries 3 meanings in 60 seconds with no time to land;
     - Final 5 seconds crammed with both climax line and final payoff action.
   - **`MINOR / 附带`:** Missing micro-transition (e.g., character stepped out but never shown stepping back in), prematurely spent payoff word, repeated sound description across consecutive beats.

---

## 3. Revising Rules: Surgical Table + 2nd Cold Read (怎么「改」剧本 — 手术对照 + 防回弹)

Never lazily rewrite the whole script from scratch (which introduces new holes while erasing what worked):
1. **Output a Surgical Revision Table (`| 冷读问题 | 改法 |`)** mapping every `BLOCKER` and `MAJOR` item to its exact surgical edit (keep this table **outside** the clean script body so it never pollutes the next cold read).
2. **Mandatory 2nd Cold Read (二遍冷读防回弹):** After applying edits, run a second blind cold read specifically checking:
   - Did every previous `BLOCKER`/`MAJOR` truly land without regressing?
   - Did the edits accidentally create a **new** consecutive duplicate beat, sound repetition, or pacing squeeze?
3. **Gate to Stage 2/3 Production:** Only advance to final shot breakdown / start-frame assets / video prompts once **`BLOCKER = 0`** and all `MAJOR` items are resolved (or explicitly accepted by the user).
