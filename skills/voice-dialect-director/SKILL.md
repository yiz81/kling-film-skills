---
name: voice-dialect-director
description: >-
  Realistic human spoken-voice, dialect, multilingual, and vocal-acting plug-in
  skill for AI film production. Strips AI/broadcast stiffness, rewrites dry lines
  into authentic lived-in speech across Mandarin, 7 Chinese regional dialects
  (Northeastern, Sichuan-Chongqing, Cantonese, Shanghainese, Northwestern/Shaanbei,
  Henan, Taiwanese), and English/Japanese/Korean with 3 intensity levels
  (lite/normal/hardcore), adds 2-4 beat emotional arcs + physical breath/micro-actions,
  checks speaking-rate timing, and compiles by default for native AI video audio
  (Kling 4.5 / 4.0) with on-demand adapters for Kling Audio 1.0 / Seed Audio / TTS.
  真实人声台词、多方言、多语种与口语表演导演外挂 Skill（去播音腔、三档方言浓度、副语言微表情联动、默认适配可灵原生出声）。
---

# Voice & Dialect Director（真实人声与方言表演导演）

Standalone plug-in skill that can be called directly to polish any dialogue, or embedded inside `kling-film-director` during Stage 2 (Voice Bible), Stage 3 (Native Video DSL), and Stage 4 (Audio Rescue).

**Default Output Target:** **Adapter A — Native AI Video Audio** (Kling 4.5 Preview / Kling 4.0 Omni), because native audio-visual co-generation delivers the most natural lip-sync, room acoustics, and facial acting. Switch to **Adapter B** (Kling Audio 1.0 / Seed Audio 1.5 redub) or **Adapter C** (CosyVoice 3.0 / Fish Speech / Seed TTS 3.0 dry stems) only when the user asks.

---

## 4-Step Human-Speech Pipeline (Always Run in Order)

### Step 1 · Strip AI / Broadcast Stiffness (去播音腔、去书面味)
Before touching dialects or tags, rewrite dry script lines into how real people actually speak under pressure:
- **Cut textbook connectors & symmetry:** Delete `首先/其次/最后`, `不仅…更…`, `这意味着`, `总而言之`, and balanced parallel triplets.
- **Allow spoken fragments & self-interruption:** Real people trail off (`……`), cut themselves off (`——`), invert word order, and repeat short words when nervous or tired.
- **No melodramatic recitation:** Replace stagey declarations with understated, physical subtext.

### Step 2 · Apply Dialect / Language & Intensity (方言与多语种口吻)
Consult [references/dialects-and-languages.md](./references/dialects-and-languages.md) to match the character's origin and choose one of 3 film-safe intensity tiers:
- **`lite` (默认影视推荐):** Keep standard syntax so any audience understands 100%, shifting only sentence-final particles, rhythm, and 1–2 regional signature words.
- **`normal`:** Full regional phrasing, authentic idiom swaps, and distinct cadence.
- **`hardcore`:** Pure local street vernacular (use when authenticity matters more than cross-region readability, or when paired with subtitles).

### Step 3 · Direct Emotional Arc, Breath & Paralinguistics (情绪弧线 + 生理副语言)
Consult [references/paralinguistics-and-adapters.md](./references/paralinguistics-and-adapters.md):
- **2–4 Turn Arc:** Never deliver a full line in one flat tone. Map *Opening Tone -> Mid-Line Physical Breath/Turn -> Closing Landing*.
- **Distinguish Two Scopes:**
  - *Sustained Vocal State* (whispering, tired, sarcastic, urgent) persists until explicitly reset to calm/casual.
  - *Point Physiological Beats* (dry cough, swallow, sigh, tongue-click, nasal chuckle, sharp inhale) take `~0.4–0.7s` each and double as **facial micro-expression triggers** (`[ACT]`) in video generation.
- **Natural Chinese Particles:** Insert lived-in particles only where a real speaker would breathe (`嗯……`、`哎……`、`啧`、`呼——`、`咳咳`、`欸？`). Never stack >=3 effects on one word.

### Step 4 · Speaking-Rate Timing Check (语速卡点硬核算)
Verify the line physically fits the shot duration without rushing:
- **Chinese spoken dialogue:** `3.5–4.2` characters/sec (slower for heavy drama/whispers: `2.8–3.4` chars/sec).
- **English spoken dialogue:** `~2.6` words/sec (`~2.0` words/sec when hushed/deliberate).
- **Physiological beat budget:** Add `+0.5s` per cough/sigh/swallow/chuckle; reserve `0.5–0.8s` at shot tail so the line never clips at the cut.

---

## Output Adapters (Auto-Select by Target Engine)

See exact syntax rules in [references/paralinguistics-and-adapters.md](./references/paralinguistics-and-adapters.md):
1. **Adapter A (DEFAULT — Native Video Audio / `kling-film-director`):**
   - **ZERO square-bracket TTS tags (`[coughs]`, `[whispering]`) inside spoken text!**
   - Split physical beats into `[ACT]` (visible micro-expression/breath) + `[AUDIO]` (English acoustic/dialect/room-space direction + native-script spoken line), plus a verbatim 6-dimension `<ROLE> VOICE LOCK` ready to paste into `[LOGIC]` and Stage 2 Voice Bible.
2. **Adapter B (On-Demand — Kling Audio 1.0 / Seed Audio 1.5 Redub):**
   - Natural-language parenthetical acting cues (`<<<audio_1>>>（四川口音普通话、轻叹气、放慢）：「……」`) with zero bracket-tag pollution.
3. **Adapter C (On-Demand — TTS Dry Stems: CosyVoice 3.0 / Fish Speech / Seed TTS 3.0):**
   - Engine-strict native tags (`[breath]` / `[laughter]` for CosyVoice; `(sighing)` / `(whispering)` for Fish Speech; whitelisted `[tag]` for Seed TTS 3.0).

---

## Concise Delivery Format
1. **角色音色锁（可直接贴入连戏表 / `[LOGIC]`）**：6-dim `<ROLE> VOICE LOCK` + `SPOKEN LANGUAGE LOCK`.
2. **可直接使用成品（默认 Adapter A，或用户指定的 B/C）**：Clean copy-ready block.
3. **极简表演与时长卡点（2–3 行）**：Emotional arc, dialect intensity (`lite/normal/hardcore`), and estimated speaking duration vs. shot length.
