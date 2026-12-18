# Optional Pack: Professional Critic & Surgical QA Lens

> **Activation:** Load when reviewing `480p` trial renders, re-checking `1080p` upscales, or executing high-precision A/B shot repairs in `kling-shot-debugger`.

## 1. `480p` Trial 3-Point Check & `1080p` Re-Check
- On a `480p` trial (`kling-video-v4_5_preview`), verify three anchors before calling `draft_to_final_video`: **(1) First contact / frame-1 continuity**, **(2) Midpoint identity & props**, and **(3) Final pose** (for tail-frame handoffs).
- **Mandatory Post-Upscale Check:** Always re-inspect the `1080p` result after `draft_to_final_video`; never assume an identical rerender.

## 2. Mute-First & Bracketing Diagnosis
- **Watch on mute first:** Verify screen direction, physical causality, and emotional turns without audio masking defects.
- **Inspect audio separately:** Confirm track existence and playback state before blaming generation; compare spoken onset against mouth motion.
- **Bracket the earliest failing beat:** Sample beginning, turn, and end, then narrow with adjacent frames. If only sparse frames are available, report a time **range**—never fabricate an exact frame timestamp.

## 3. Surgical Repair Output Contract
Before editing a single word of the prompt:
1. **Lock what already passes:** Explicitly list elements that must remain untouched.
2. **Isolate one earliest cause:** Separate observed evidence from competing hypotheses; simplify secondary clutter before splitting (`Class D`).
3. **Emit copyable patch + visible pass condition:** Provide the minimal replacement clause alongside an objective visual/audio test (e.g., *"sole stays aligned to one floor mark until push-off"*, *"turn direction remains readable on mute"*). Retain model/input/seed where supported for clean A/B comparison.
