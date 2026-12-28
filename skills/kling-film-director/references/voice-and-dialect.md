# Atomic Module: Custom Voice Sculpting, Dialects & Vocal Acting (自由捏音色 · 方言 · 表演原子模块)

> **Scope & Design:** Mandatory whenever any character speaks (Mandarin, regional dialects, or foreign languages). **NEVER restrict the user to Kling's preset voice catalog.** Always sculpt bespoke voices directly from the character's physicality, age, health/injury, social register, and dialect—supporting both **one-pass native video prompting (default)** and **audio-model voice sculpting (`voice_design` / `voice_clone`)** when cross-episode reusable voice assets are needed.

---

## 0. Two Ways to Sculpt a Character's Voice (自由捏音色双路径 · 严禁偷懒套预设库)

**Hard Rule:** Never lazily pull a generic preset from a platform voice catalog unless the user explicitly supplies an existing `VOICE_ID`. Always sculpt a bespoke voice from the character's physicality, age, health/injury, status, and dialect:

| Path | When to Use | How It Works |
| :--- | :--- | :--- |
| **Path 1 · Prompt-Sculpted Native Voice** *(Default — One-Pass)* | Standard Kling 4.5 / 4.0 native video generation | Sculpt the voice directly inside the video prompt via the **6-Dimension Acoustic Recipe** (`[LOGIC]` `<ROLE> VOICE LOCK` + `[AUDIO]` delivery) derived from the character's anatomy, age, health/injury, status, and dialect. |
| **Path 2 · Audio-Model Voice Sculpting (`voice_design` / `voice_clone`)** | Multi-episode series (e.g., 10-ep drama) or whenever the user wants to **audition & lock a truly bespoke reusable voice** | Output the **Sculpting Recipe + 10s 3-Beat Dry Audition Line** below for an audio model (e.g., MiniMax `voice_design` / `seed-audio-1.0`, ElevenLabs Voice Design, CosyVoice 3.0, Fish Speech). **Pause for user approval before calling any audio-generation tool.** Once approved, save the 5–15s dry sample (`voice_sample_path`) to reuse directly OR upload to Kling `voice_create` as a **custom personal `VOICE_ID`**. |

### Concrete Voice Sculpting Recipe & 10s 3-Beat Audition Rule (防糊弄实操模板)
Never output vague one-liners like `"20yo cold handsome male, deep voice"`. Every sculpted voice (Path 1 or Path 2) MUST specify all 6 acoustic dimensions:
1. **Anatomy, Age & Physical State:** Age, gender, build, health/fatigue/injury affecting breath (e.g., *20yo slender male weakened by imprisonment, shallow breath but rigid spine*).
2. **Pitch & Resonance Chamber:** Exact register + placement (*brittle low-mid tenor, narrow chest resonance, cold metallic edge*).
3. **Vocal Cord Grain:** Surface texture (*dry fatigued rasp, slight throat tightness, zero studio announcer smoothness*).
4. **Dialect / Language & Intensity:** Native spoken language + `lite/normal/hardcore` regional cadence (*natural conversational Mandarin with restrained northern poise*).
5. **Emotional Dynamic Range:** Baseline restraint + ceiling (*icy understatement at rest, blade-sharp snap when provoked, never melodramatic shouting*).
6. **Clean Dry Recording Constraint (Required for Path 2 Samples):** *Close-mic studio-dry clean voice, zero background music, zero room reverb, zero ambient noise*—so the exported 5–15s sample clones cleanly into `voice_create` without noise contamination.

**10-Second 3-Beat Audition Line (Path 2 试音台词铁律 — 35–42 Chinese chars):**
Design one 10s line containing **3 distinct acting beats** so one audition proves the voice can carry the whole series:
- *Beat 1 (Flat baseline):* Calm understated opening;
- *Beat 2 (Physiological turn):* Brief breath/pause or restrained scoff (`……` / `呵`);
- *Beat 3 (Dynamic landing):* Drop to a hushed threat or taut emotional edge.
*Example (Pei Jin audition, ~10s):* `「闻大小姐金尊玉贵，跑来这腌臜地儿……（极轻冷笑，停半拍）怎么，怕我死不透，特来补一刀？」`

---

## 1. Four-Step Human-Speech Pipeline (Compile Directly Into Video Prompt)

1. **Strip AI / Broadcast Stiffness (去播音腔、去书面味):**
   - Cut textbook connectors (`首先/其次/最后`, `不仅…更…`, `这意味着`, `总而言之`) and balanced parallel triplets.
   - Use lived-in spoken fragments, natural contractions, trailing pauses (`……`), and abrupt self-interruptions (`——`). Ban canned clichés (`我愣了一下`, `你听我解释`, `一切都将改变`).
2. **Apply Dialect / Language & Intensity (方言与三档浓度):**
   - **`lite` (影视默认推荐):** Standard grammar (100% understood nationwide) + authentic regional cadence, sentence-final particles, and English accent lock (`subtle Sichuan-inflected Mandarin`).
   - **`normal`:** Full regional phrasing, high-frequency local verbs/pronouns, and distinct cadence.
   - **`hardcore`:** Pure local street vernacular (best paired with subtitles; if native video audio drifts toward Mandarin on rare local words, see Optional Fallback at bottom).
3. **Direct 2–4 Turn Emotional Arc + Physiological Micro-Actions (情绪弧线与副语言):**
   - Never deliver a line in one flat tone. Map *Opening Tone -> Mid-Line Breath/Physical Turn -> Closing Landing*.
   - **Zero TTS Bracket Leakage in Native Video:** NEVER write `[coughs]`, `[whispering]`, `(sighing)`, or `<strong>` inside the video prompt. Instead, split every physical beat (`~0.4–0.7s`) into **`[ACT]`** (visible micro-expression/body cue) + **`[AUDIO]`** (English acoustic delivery + natural Chinese/native spoken line with lived-in particles like `嗯……`、`哎……`、`啧`、`呼——`、`咳咳`、`欸？`).
   - Reset sustained vocal states explicitly when returning to calm/normal speech; never stack opposing cues (`whispering` + `shouting`, `slow` + `hurried`); at most 1 vocal shift per `8–15` Chinese characters.
4. **Speaking-Rate Timing & Multi-Speaker Hygiene (语速卡点与多人防串音):**
   - **Chinese:** `3.5–4.2` chars/sec (heavy drama/whispers: `2.8–3.4` chars/sec); **English:** `~2.6` words/sec (`~2.0` hushed). Add `+0.5s` per physiological beat and reserve `0.5–0.8s` clearance before shot cut.
   - **Multi-Speaker Separation:** Deliberately separate vocal registers/textures between speakers in the same scene (e.g., low dry baritone vs. crisp contralto), stagger turns by `0.4–0.8s`, and explicitly declare **on-screen lip-sync** vs. **off-screen / J-L cut voice**.
   - **Cross-Act Lock:** Copy each role's 6-dim `VOICE LOCK` verbatim across all acts—never improvise fresh adjectives per act.

---

## 2. Chinese Dialects & Multilingual Reference Table (普通话 + 7 大方言 + 英/日/韩)

> **Critical Rule:** Write spoken dialogue in **native script** AND lock the exact dialect/accent in English inside `SPOKEN LANGUAGE LOCK` + `<ROLE> VOICE LOCK`. **Never write `"Chinese-accented"`** when the character speaks Chinese.

| Register / Dialect | English Accent Lock (for `[LOGIC]` / `[AUDIO]`) | Core Particles & Cadence | Example (`原句 -> 影视口语`) |
| :--- | :--- | :--- | :--- |
| **普通话生活口语** | `natural conversational Beijing/northern Mandarin, zero broadcast announcer polish` | `嗯……`、`哎`、`那啥`、`得了`、`行吧`；吞尾音、短气口 | “这件事非常困难” -> “这事儿吧……真不好办。” |
| **东北话** | `natural Northeastern Chinese Mandarin (Dongbei accent), warm candid falling-rising cadence` | `嗷`、`咋`、`整`、`贼`、`那指定`、`别介`、`拉倒吧` | “别紧张，我来处理” -> *(lite)* “别慌嗷，这事儿交给我整。” / *(normal)* “你稳住，这事儿我来整，指定差不了。” |
| **川渝话** | `authentic Sichuan-Chongqing dialect Mandarin, relaxed melodic tone-contour, soft flat retroflexes` | `嘛`、`撒`、`哦`、`莫`、`啷个`、`要得`、`晓得`、`巴适` | “别着急，慢慢说” -> *(lite)* “你莫慌嘛，慢慢讲。” / *(normal)* “急啥子嘛，坐倒慢慢摆。” |
| **粤语** | `authentic Hong Kong / Pearl River Delta Cantonese (Yue Chinese), crisp tonal shifts, clipped pragmatic endings` | `啦`、`啫`、`㗎`、`唔好`、`睇下`、`搞掂`、`點算`、`係咪` | “确定没人跟着？” -> *(lite)* “你肯定冇人跟住你？” / *(normal)* “喂，真係冇人跟尾㗎嘛？” |
| **上海话 / 沪普** | `authentic Shanghainese (Wu Chinese) / soft Shanghai-accented Mandarin, gentle nasal vowels, unhurried poise` | `侬`、`伐`、`额`、`搿个`、`老灵额`、`勿要`、`晓得伐` | “不能放这里” -> *(lite)* “搿个东西勿好放勒此地伐。” / *(normal)* “侬听我讲，搿个物事勿好摆勒搿搭额。” |
| **西北 / 陕北话** | `earthy Northwestern Shaanxi Mandarin, dry open-throat projection, grounded heavy cadence` | `咋`、`额`、`哈`、`嫑`、`美得很`、`碎娃`、`弄啥咧` | “天黑了赶紧回家” -> *(lite)* “天擦黑了，赶紧回屋去。” / *(normal)* “天麻麻黑咧，嫑磨蹭，赶紧回屋去。” |
| **河南话** | `grounded Henan Central Plains Mandarin, steady low-mid cadence, crisp direct endings` | `中`、`弄啥嘞`、`咋弄`、`得劲`、`不沾弦`、`妥了` | “这样安排可以吗？” -> *(lite)* “这么弄，你看中不中？” / *(normal)* “就这么着，妥妥的，中不中？” |
| **台湾腔 / 国语** | `natural colloquial Taiwanese Mandarin, soft un-retroflexed sibilants, gentle rising sentence tails` | `欸`、`啦`、`喔`、`吼`、`真的假的`、`蛮…的` | “你真的要走吗？” -> *(lite)* “你真的确定要走喔？” / *(normal)* “欸，你真的决定要走了喔？不要这样啦。” |
| **American / British EN** | `contemporary conversational American English` / `understated London British English` | Use contractions (`don't`, `it's`), `4–9` words/breath, zero theatrical elocution | — |
| **Japanese (日本語)** | `natural contemporary Tokyo Japanese, restrained conversational pitch-accent, soft breathy endings` | Lived-in endings (`…かな`, `…でしょ`, `いや、別に`) + soft inhalations (`あっ…`, `えっと…`) | — |
| **Korean (한국어)** | `natural Seoul conversational Korean, realistic casual-to-polite register shifts` | Match `반말`/`존댓말`, fillers (`아…`, `아니`, `잠깐만`), trailing endings (`…거든`, `…잖아`) | — |

---

## 3. Physiological Beat -> Native Video `[ACT]` + `[AUDIO]` Mapping

| Physiological Beat | `[ACT]` Visual Micro-Expression | `[AUDIO/VFX/ENV/TRANS]` Acoustic Direction | Chinese Particle |
| :--- | :--- | :--- | :--- |
| **Tired Sigh** | shoulders sink slightly, slow exhale | quiet weary sigh before speaking | `唉……` / `呼——` |
| **Sharp Inhale / Gasp** | eyes widen fractionally, sudden chest intake | sharp intake of breath | `嘶——` / `欸？` |
| **Dry Cough / Throat Clear** | shoulders hitch, hand half-rises | tight dry cough / quiet throat clear | `咳咳` / `嗯哼` |
| **Tense Swallow** | throat visibly swallows, jaw tightens | audible dry swallow, voice tight | `那个……` |
| **Restrained Chuckle / Scoff** | corner of mouth twitches briefly | low nasal chuckle / dry scoff under breath | `呵……` / `啧` |
| **Tongue Click** | brow knits, gaze flicks away | sharp tongue-click, dry sarcastic drawl | `啧……` |
| **Close Whisper** | leans in slightly, lips barely parting | close-mic hushed whisper, breathy | `嘘……` / `小声点` |

**One-Pass Native Video Example (Sichuan `lite`, 6.5s shot — compiled directly into `[EXECUTION]`):**
```text
[ACT] OLD CHEN sets the enamel mug down with a tired exhale, shoulders sinking an inch before glancing sideways at the half-open door -> [AUDIO/VFX/ENV/TRANS] Close dry small-room acoustics, muffled rain outside; OLD CHEN, Sichuan-inflected Mandarin, gravelly low baritone, quiet weary sigh then drops to a hushed cautious murmur: "哎……莫慌嘛。咳……小声点，门外头还有人。"
```

*(Optional fallback ONLY if user explicitly requests external audio/TTS syntax: Kling Audio 1.0 uses parenthetical acting cues `<<<audio_1>>>（轻叹气、四川口音）：「……」`; CosyVoice uses `[breath]`/`[laughter]`; Fish Speech uses `(sighing)`/`(whispering)`; Seed TTS 3.0 uses whitelisted `[coughs]`/`[whispering]`.)*
