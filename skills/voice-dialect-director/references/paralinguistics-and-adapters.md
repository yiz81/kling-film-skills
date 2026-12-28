# Paralinguistics, Vocal Acting & 3-Engine Output Adapters

---

## 1. Physiological Paralinguistics & Facial Micro-Expression Map

Point physiological beats (`~0.4–0.7s` each) make AI voices sound alive AND trigger matching facial/body acting in native video models.

| Beat Category | Native Video `[ACT]` + `[AUDIO]` Translation (Adapter A — Default) | Chinese Particle Pair | TTS Native Tag (Adapter C Only) |
| :--- | :--- | :--- | :--- |
| **Breath / Sigh** | `[ACT]` shoulders drop slightly, slow exhale -> `[AUDIO]` quiet tired sigh before speaking | `唉……` / `呼——` | Seed: `[sighs]` / Cosy: `[breath]` / Fish: `(sighing)` |
| **Sharp Inhale / Gasp** | `[ACT]` eyes widen fractionally, sudden chest intake -> `[AUDIO]` sharp intake of breath | `嘶——` / `欸？` | Seed: `[gasps]` / Fish: `(gasping)` |
| **Dry Cough / Throat Clear** | `[ACT]` shoulders hitch, hand half-rises -> `[AUDIO]` tight dry cough / quiet throat clear | `咳咳` / `嗯哼` | Seed: `[coughs]` / `[clears throat]` / Cosy: `[cough]` |
| **Swallow / Tension** | `[ACT]` throat visibly swallows, jaw tightens -> `[AUDIO]` audible dry swallow, voice tight | `那个……` | Seed: `[swallows]` |
| **Restrained Chuckle / Scoff** | `[ACT]` corner of mouth twitches briefly -> `[AUDIO]` low nasal chuckle / dry scoff under breath | `呵……` / `啧` | Seed: `[chuckles]` / `[scoffs]` / Cosy: `[laughter]` / Fish: `(chuckling)` |
| **Tongue Click / Annoyance** | `[ACT]` brow knits, gaze flicks away -> `[AUDIO]` sharp tongue-click, dry sarcastic drawl | `啧……` | Seed: `[clicks tongue]` |
| **Whisper / Close Intimacy** | `[ACT]` leans in 3 inches, lips barely parting -> `[AUDIO]` close-mic hushed whisper, breathy | `嘘……` / `小声点` | Seed: `[whispering]` / Fish: `(whispering)` |
| **Stammer / Hesitation** | `[ACT]` eyes dart down, lips part twice -> `[AUDIO]` hesitant uneven cadence, brief pause | `那、那个……` | Seed: `[stammering]` / Fish: `(break)` |

### Hard Vocal Discipline Rules
- **Reset Sustained States:** If a character whispers, shouts, or trembles on Beat 1, explicitly describe returning to a calm/steady register on Beat 2 (`recovers steady low register` / `[calm]`).
- **No Contradictory Stacking:** Never combine opposing pairs (`whispering + shouting`, `slow + hurried`, `very low pitch + high pitch`, `happy + hopeless`).
- **Sparse Density:** At most 1 emotional/physiological shift every `8–15` Chinese characters (`10–18` English words). Over-tagging causes erratic speech.

---

## 2. Three Output Adapters (Zero Syntax Collision)

### Adapter A · Default — Native AI Video (`kling-film-director` / Kling 4.5 & 4.0)
- **Strict Rule:** **NEVER** output `[coughs]`, `[whispering]`, `(sighing)`, or `<strong>` inside the prompt prose or spoken quote.
- **How to Format:**
  1. Put `SPOKEN LANGUAGE LOCK` + 6-dim `<ROLE> VOICE LOCK` in `[LOGIC]` (copied verbatim across all acts).
  2. Put the physical trigger in `[ACT]` and the vocal delivery + room acoustics + native-script quote in `[AUDIO/VFX/ENV/TRANS]`.
- **Example (Sichuan `lite`, 6.5s shot):**
  ```text
  [ACT] OLD CHEN sets the enamel mug down with a tired exhale, shoulders sinking an inch before glancing sideways at the half-open door -> [AUDIO/VFX/ENV/TRANS] Close dry small-room acoustics, muffled rain outside; OLD CHEN, Sichuan-inflected Mandarin, gravelly low baritone, quiet weary sigh then drops to a hushed cautious murmur: "哎……莫慌嘛。咳……小声点，门外头还有人。"
  ```

### Adapter B · On-Demand — Kling Audio 1.0 (`kling-ai-generate-audio`) / Seed Audio 1.5 Redub
- **Strict Rule:** Zero square-bracket tags; use natural-language parenthetical acting cues + `<<<audio_N>>>` (Kling Audio 1.0) or `@音频N` (Seed Audio 1.5), and keep total Chinese characters `<= duration × 4.2` with `0.5–0.8s` tail clearance.
- **Example (Kling Audio 1.0):**
  ```text
  <<<audio_1>>>（50岁男性，轻度四川口音普通话，低沉沙哑，先轻叹一口气再压低声音带警惕感）：「哎……莫慌嘛。咳，小声点，门外头还有人。」背景保持小木屋干声底噪与窗外闷雨声，对白结束后留半秒雨声收尾。
  ```

### Adapter C · On-Demand — TTS Dry Stems (Then Audio-Drive Video)
Use only when the user explicitly wants to pre-generate dry voice stems via TTS first:
- **Seed TTS 3.0:** Whitelisted lowercase `[tag]` (`[sighs][tired]哎……莫慌嘛。[coughs][whispering]小声点，门外头还有人。`) — max 2 tags per spot; reset strong states with `[calm]` / `[casual]`.
- **CosyVoice 3.0:** Instruct dialect + inline `[breath]`, `[laughter]`, `[cough]`, `<strong>emphasis</strong>`, `<laughter>...</laughter>`.
- **Fish Speech (S2-Pro / Drama 3):** Inline English parentheses `(sighing)`, `(whispering)`, `(chuckling)`, `(break)`, `(long-break)`.
