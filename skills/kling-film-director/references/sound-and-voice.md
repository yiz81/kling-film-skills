# 4-Layer Cinematic Soundscape, Acoustic Space & Physical Foley (声场 · 拟音 · 环境音 · 配乐专家)

> **Single-Responsibility Boundary:** This module owns **non-voice audio, spatial acoustics, physical Foley, score cadence, and 4-layer mixing**. For all **spoken voice sculpting, 6-dim `VOICE LOCK`, dialects, paralinguistics, and speaking-rate timing**, use [voice-and-dialect.md](./voice-and-dialect.md) exclusively.

---

## 1. Four-Layer Soundscape Priority (四层电影声音优先级)

Apply only layers needed for this piece. Explicit silence overrides all sound suggestions including ambience and ending cues. No dialogue does not imply a muted soundtrack.

Balance every shot's `[AUDIO/VFX/ENV/TRANS]` in strict priority order:

| Priority | Layer | Rule & Prompting Craft |
| :--- | :--- | :--- |
| **1 (Highest)** | **Dialogue & Breath (`VO`)** | Always clear and intelligible (authored via [voice-and-dialect.md](./voice-and-dialect.md)); music and dense ambience duck cleanly underneath speech. |
| **2** | **Contact-Bound Foley & SFX (`SFX`)** | Bind sound to exact on-screen physical contact + material + transient (e.g., `wet leather boot slapping cold tile`, `heavy iron deadbolt snapping shut`). Never write vague `"sound effects"`. |
| **3** | **Room Tone & Ambience (`AMB`)** | Continuous spatial bed establishing weather, time, and enclosure (`low 60Hz fluorescent hum + distant subway rumble`; `snow ticking on oiled paper + muffled wind outside`). Bridge across cuts with **J-cuts / L-cuts** so room tone never snaps off unnaturally at a cut. |
| **4 (Lowest)** | **Score & Vacuum Silence (`MUS`)** | **Start dry** when building tension. **Multi-act series rule:** default to **zero per-act random BGM** (keep clean dialogue + Foley + consistent room tone so acts never clash musically at seams; lay one unified BGM track in post instead). Avoid double-end long `[HOLD]` freezes across act boundaries (prevents 5–7s dead-air stalls). Prefer `vacuum silence` or `HARD CUT TO BLACK` over clichéd trailer stings (`no generic trailer braam`). |

---

## 2. Acoustic Space & Proximity (让声音“长”在空间里)

Match every voice and Foley transient to the physical room and camera distance—never sound like dry studio audio pasted onto a wide outdoor shot:
- **Small enclosed room:** `close, dry intimate room acoustics, minimal reverb, subtle clothing rustle`
- **Concrete tunnel / hall / temple:** `hollow medium-long slapback reverb, footsteps and voice echoing off stone walls`
- **Outdoors / wind / rain:** `open-air outdoor vocal decay, light wind buffeting microphone edge, voice slightly distant at 4 meters`
- **Occluded / behind barrier:** `muffled low-pass filtering through heavy wooden door / thick glass`

---

## 3. Physical-Material Foley & Ending Cadence Quick Reference

Specify **material + action + distance** and an explicit ending cadence:
- **Urban / Drama / Vlog:** distant muffled rain on glass, low AC room hum, ceramic mug thudding onto bare wood, phone buzzing twice on desk, glass door chime.
- **Period / Action / Wuxia:** wind snapping heavy linen sleeves, heavy rain hammering bluestone, crisp steel unsheathing ring, gravel crunching under wet boots, distant low thunder roll.
- **Food / Drink / Tactile Macro:** thick liquid glugging over ice, ice cracking cleanly against thick crystal glass, soda fizz sparkling close-mic, hot oil sizzling sharply.
- **Tech / Product / UI:** matte aluminum fingertip brush, damped magnetic lid snapping shut cleanly, crisp mechanical keystroke, subtle air whoosh.
- **Optional ending examples (last `0.5–0.8s`):** Indie/warm -> clean guitar chord + finger snap or single piano decay; Tech/sleek -> hard bass cut leaving clean half-second silence; Thriller/action -> single heavy drum transient cutting abruptly into pure rain/wind room tone.

---

## 4. Stem Organization & Optional Post-Audio Rescue
- **Multi-Act / Standalone Audio Stem Naming:** Organize audio deliverables cleanly by layer prefix: `VO_*` (dialogue), `SFX_*` (action/foley), `AMB_*` (room tone & weather), `MUS_*` (score motifs).
- **Optional Fallback Only (Post-Audio Rescue via `kling-ai-generate-audio`):** Default is always one-pass native video audio. Only if a generated video's visuals pass QA completely while its native audio failed, suggest rescuing the audio track via `kling-ai-generate-audio` (`pro` 4-stem ZIP: `mix`/`voice`/`sfx`/`music`) instead of re-rolling video.
