# Spoken Voice Directing, Vocal Acting & 4-Layer Soundscape

Audio is half the film. Never leave dialogue as flat text-to-speech or pad scenes with generic `"dramatic music"`. Design **spoken voice acting** and **four synchronized audio layers** with the same rigor as camera blocking.

---

## 1. Spoken Voice & Vocal Acting Direction (说话人声导演体系)

### A. Cross-Act Voice Bible (跨幕音色锁 — Write Once, Reuse Verbatim)
Whenever a character speaks across 1+ acts, define their **6-Dimension Voice Lock** once in the Stage 2 《分幕与连戏表》 (and `cast.<ROLE>.voice_lock`) and **copy it verbatim** into `[LOGIC]` of every act where they speak—never improvise fresh adjectives per act (which causes voice drift):

1. **Identity, Language & Natural Accent:** Age, gender, exact spoken language in native script (e.g., `Mandarin Chinese`, `Cantonese`, `American English`). *Never write `"Chinese-accented"` when the character speaks Chinese.*
2. **Pitch & Resonance Chamber:** Vocal register and body resonance (`chest-resonant low baritone`, `warm contralto`, `tight high tenor`, `thin reedy treble`).
3. **Timbre Texture:** Vocal cord grain (`dry gravelly rasp`, `airy breathy velvet`, `crisp clear`, `hoarse fatigued`, `slight nasal edge`).
4. **Cadence & Breath Groups:** Tempo, phrasing rhythm, and natural pause habits (`slow deliberate short breath groups`, `clipped urgent bursts`, `uneven hesitant pacing`).
5. **Articulation & Micro-Quirks:** Physical speech habits (`tight-jaw restraint`, `swallowed sentence endings`, `audible dry swallow before speaking`, `subtle vocal fry on low notes`).
6. **Dynamic Ceiling & Mic Distance:** Volume limit and acoustic intimacy (`hushed under-breath whisper, never shouting`, `close-mic dry intimacy`, `controlled room-level projection, zero operatic melodrama`).

### B. Line-by-Line Vocal Acting, Dialects & Speaking-Rate Timing
AI models read textbook prose robotically. Whenever a scene has dialogue—especially regional Chinese dialects (东北/川渝/粤语/上海/西北/河南/台湾腔), lived-in Mandarin, or English/Japanese/Korean—invoke the companion **`voice-dialect-director`** skill if available in the host (defaulting to **Adapter A: Native AI Video** with zero `[coughs]` bracket-tag leakage); if running standalone without it, apply these built-in rules directly:
- **Spoken Colloquial Hygiene:** Write how people actually talk—short breath groups, natural contractions, spoken fragments, and `lite` (default) / `normal` / `hardcore` dialect intensity. Cut literary exposition and broadcast-announcer polish.
- **Anchor Breath & Physicality Before/Between Words:** Split physiological triggers into `[ACT]` (visible micro-expression: sigh, dry cough, swallow, tongue-click) and `[AUDIO]` (quiet weary exhale, hushed murmur, natural particles like `嗯……`/`哎……`/`啧`), giving every line a **2–4 turn emotional arc**.
- **Speaking-Rate Budget:** Check `3.5–4.2` Chinese chars/sec (`~2.6` English words/sec), `+0.5s` per physiological beat, and `0.5–0.8s` clearance before shot cut so lines never rush or clip.
- **Tie Voice to Physical Action:** State what the body is doing while speaking (e.g., *speaks without turning around, breath clouding in cold air*; *mutters while tightening bandage with teeth*).

### C. Multi-Speaker Separation & Lip-Sync Hygiene
- **Acoustic Contrast Between Speakers:** When 2+ characters share a scene, deliberately separate their vocal registers and textures (e.g., one low dry baritone vs. one crisp mid-high contralto) so native audio models never blend their voices together.
- **No Accidental Overlapping Speech:** Stagger dialogue beats with at least `0.4–0.8s` reaction/breath clearance unless chaotic crowd overlap is explicitly desired.
- **On-Screen vs. Off-Screen Clarity:** Explicitly tag whether the speaker's mouth is visible (`on-screen, clean natural lip-sync`) or off-screen (`OFF-SCREEN voice from behind the door` / `J-cut voice enters 0.5s before cut to speaker`). Never give an off-screen line without declaring it off-screen.

### D. Acoustic Space & Proximity (让声音“长”在空间里)
Voices must match the room and camera distance—never sound like dry studio narration pasted onto a wide outdoor shot:
- **Small enclosed room:** `close, dry intimate room acoustics, minimal reverb, subtle clothing rustle`
- **Concrete tunnel / hall / temple:** `hollow medium-long slapback reverb, footsteps and voice echoing off stone walls`
- **Outdoors / wind / rain:** `open-air outdoor vocal decay, light wind buffeting microphone edge, voice slightly distant at 4 meters`
- **Occluded / behind barrier:** `muffled low-pass voice filtering through heavy wooden door / thick glass`

---

## 2. Four-Layer Cinematic Soundscape (四层电影声音架构)

Every shot's `[AUDIO/VFX/ENV/TRANS]` should consciously balance these four layers in strict priority order:

| Priority | Layer | Rule & Prompting Craft |
| :--- | :--- | :--- |
| **1 (Highest)** | **Dialogue & Breath** | Always clear and intelligible; music and dense ambience duck cleanly underneath speech. |
| **2** | **Contact-Bound Foley & SFX** | Bind sound to exact on-screen physical contact + material + transient (e.g., `wet leather boot slapping cold tile`, `heavy iron deadbolt snapping shut`, `steel chisel biting dry pearwood`). Never write vague `"sound effects"`. |
| **3** | **Room Tone & Ambience** | Continuous spatial bed establishing weather, time, and enclosure (`low 60Hz fluorescent hum + distant subway rumble`; `snow ticking on oiled paper + muffled wind outside`). Bridge across cuts with **J-cuts / L-cuts** so room tone never snaps off unnaturally at a cut. |
| **4 (Lowest)** | **Score & Vacuum Silence** | **Start dry** when building tension. Anchor any musical entry to a physical transient (door slam, eye-lock, impact). Prefer `vacuum silence` or `HARD CUT TO BLACK` over clichéd trailer stings (`no generic trailer braam`, `no melodramatic synth swell`). |

### Physical-Material Foley & Ending Cadence Quick Reference
Never write vague `"cool SFX"` or `"dramatic music"`. Specify **material + action + distance** and an explicit ending cadence:
- **Urban / Drama / Vlog:** distant muffled rain on glass, low AC room hum, ceramic mug thudding onto bare wood, phone buzzing twice on desk, glass door chime.
- **Period / Action / Wuxia:** wind snapping heavy linen sleeves, heavy rain hammering bluestone, crisp steel unsheathing ring, gravel crunching under wet boots, distant low thunder roll.
- **Food / Drink / Tactile Macro:** thick liquid glugging over ice, ice cracking cleanly against thick crystal glass, soda fizz sparkling close-mic, hot oil sizzling sharply.
- **Tech / Product / UI:** matte aluminum fingertip brush, damped magnetic lid snapping shut cleanly, crisp mechanical keystroke, subtle air whoosh.
- **Ending Cadence (last `0.5–0.8s`):** Indie/warm -> clean guitar chord + finger snap or single piano decay; Tech/sleek -> hard bass cut leaving clean half-second silence; Thriller/action -> single heavy drum transient cutting abruptly into pure rain/wind room tone.

---

## 3. Audio Routing Across Models & Post-Fix Handoff

- **Gear 1 (`kling-video-v4_5_preview`):** Relies on native audio generation driven by your verbatim 6-dim `VOICE LOCK` + 4-layer `[AUDIO/VFX/ENV/TRANS]`. Always keep `audio: true` when dialogue/foley is scripted.
- **Gear 2 (`kling-video-v4_0` Omni):** When strict cross-act voice identity is critical and the account has `voice_list` / `voice_create`, bind a persistent `VOICE_ID` slot instead of relying on text timbre alone.
- **Post-Audio Rescue & Stem Naming (Kling Audio 1.0 — `kling-ai-generate-audio`):** If a generated video's visuals, acting, and lip-sync pass QA but the voice timbre, foley, or mix is weak, **do not re-roll the whole video**. Recommend switching to `kling-ai-generate-audio` (`text_to_audio` in `pro` mode -> 4-stem ZIP: `mix`, `voice`, `sfx`, `music`, with `VOICE_ID` slots `<<<audio_1..10>>>`) to regenerate/mix clean stems separately.
- **Voice Audition & Delivery Asset Naming (多幕/独立音频交付推荐规范):** For multi-act or standalone audio packages, audition and lock key speaking voices first (`VO_<role>` — `待选` -> `已锁`), and organize stems cleanly by layer prefix: `VO_*` (dialogue), `SFX_*` (action/foley), `AMB_*` (room tone & weather), `MUS_*` (score motifs).
