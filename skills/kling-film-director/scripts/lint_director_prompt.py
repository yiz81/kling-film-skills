#!/usr/bin/env python3
"""Deterministic linter for 5-block Kling 4.5+ directorial DSL prompts."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Optional

REQUIRED_BLOCKS = ["[INTENT]", "[LOGIC]", "[AESTHETIC]", "[OPENING]", "[EXECUTION]"]
SPEECH_RE = re.compile(r'DIALOGUE|:\s*"[^"]+"|“[^”]+”|「[^」]+」')
QUOTED_DIALOGUE_RE = re.compile(r'["“「]([^"”」]{2,})["”」]')
CJK_CHAR_RE = re.compile(r"[\u4e00-\u9fff]")
TTS_BRACKET_LEAK_RE = re.compile(
    r"\[(?:happy|excited|confident|reassuring|curious|surprised|thoughtful|serious|"
    r"calm|casual|sad|disappointed|hopeless|distressed|desperate|pleading|sympathetic|"
    r"guilty|embarrassed|nervous|worried|fearful|panicked|angry|frustrated|disgusted|"
    r"sarcastic|bored|indifferent|laughing|crying|whispering|shouting|muttering|muffled|"
    r"stammering|weak|tired|in pain|panting|trembling|soft|slow|very slow|fast|very fast|"
    r"hurried|slightly hurried|quiet|very quiet|loud|very loud|low pitch|very low pitch|"
    r"high pitch|very high pitch|laughs|chuckles|giggles|sighs|inhales|inhales deeply|"
    r"gasps|exhales|exhales sharply|pants|wheezing|coughs|cough|clears throat|swallows|"
    r"sniffs|snorts|sneezes|yawns|smacks lips|clicks tongue|grunts|groans|scoffs|"
    r"whimpers|cries|sobs|wails|screams|breath|laughter)\]"
    r"|\((?:sighing|whispering|chuckling|laughing|panting|gasping|break|long-break)\)"
    r"|</?(?:strong|laughter)>",
    re.IGNORECASE,
)
HOLD_TAG_RE = re.compile(r"\[(?:HOLD|SILENCE|MINIMAL)\]", re.IGNORECASE)
TIMBRE_KEYWORDS = (
    "baritone", "tenor", "alto", "soprano", "bass", "register", "pitch",
    "timbre", "raspy", "breathy", "hoarse", "dry", "warm", "clear",
    "crisp", "nasal", "gravelly", "resonant", "husky", "thin", "soft",
    "metallic", "whisper", "creaky", "smooth",
)


MODEL_DURATION_CAPS = {
    "kling-video-v4_5_preview": 45,
    "kling-video-v4_0": 30,
    "kling-video-v4_0_flash": 20,
}


def lint_prompt(
    text: str,
    duration: int,
    start_frame: str,
    conflict_pairs: list[str],
    raw_bytes: Optional[bytes] = None,
    model: str = "kling-video-v4_5_preview",
) -> dict:
    errors = []
    warnings = []

    max_cap = MODEL_DURATION_CAPS.get(model, 45)
    if duration > max_cap or duration < 3:
        errors.append(
            f"MODEL_DURATION_EXCEEDED: duration={duration}s outside {model} supported range (3..{max_cap}s)."
        )

    # 1. Required blocks & ordering
    positions = {}
    for block in REQUIRED_BLOCKS:
        idx = text.find(block)
        if idx == -1:
            errors.append(f"MISSING_BLOCK: Required section {block} not found.")
        else:
            positions[block] = idx

    if len(positions) == len(REQUIRED_BLOCKS):
        ordered = [positions[b] for b in REQUIRED_BLOCKS]
        if ordered != sorted(ordered):
            errors.append(
                "BLOCK_ORDER_ERROR: Must appear in order: " + " -> ".join(REQUIRED_BLOCKS)
            )

    # 2. Execution shot analysis
    exec_text = ""
    if "[EXECUTION]" in positions:
        exec_text = text[positions["[EXECUTION]"] + len("[EXECUTION]") :].strip()
    shot_line_re = re.compile(r"^(?:\[?\d+(?::\d+)?(?:\.\d+)?s?\s*[–—-]\s*\d+(?::\d+)?(?:\.\d+)?s?\]?\s*[:：]?\s*)?\[CAM\]")
    shot_lines = [
        ln.strip()
        for ln in exec_text.splitlines()
        if shot_line_re.match(ln.strip())
    ]

    if not shot_lines:
        errors.append("NO_SHOTS: [EXECUTION] contains zero '[CAM] ...' shot lines.")
    else:
        for i, ln in enumerate(shot_lines, 1):
            if "->" not in ln or "[ACT]" not in ln or "[AUDIO/VFX/ENV/TRANS]" not in ln:
                errors.append(
                    f"MALFORMED_SHOT_{i}: Shot line missing '-> [ACT]' or '-> [AUDIO/VFX/ENV/TRANS]'."
                )

    # 3. Shot budget & per-shot density (exempting intentional [HOLD]/[SILENCE]/[MINIMAL] shots)
    shot_count = len(shot_lines)
    hold_count = sum(1 for s in shot_lines if HOLD_TAG_RE.search(s))
    if duration >= 40 and shot_count > 0:
        if shot_count < 8 and hold_count == 0:
            warnings.append(
                f"LOW_SHOT_COUNT: {shot_count} shots for {duration}s; consider 14-21 shots or tag intentional stillness with [HOLD]/[SILENCE]."
            )
        elif shot_count > 26:
            warnings.append(
                f"HIGH_SHOT_COUNT: {shot_count} shots for {duration}s (~{duration/shot_count:.2f}s/shot) may feel rushed."
            )
    elif 15 <= duration <= 25 and shot_count > 12:
        warnings.append(
            f"HIGH_SHOT_COUNT: {shot_count} shots in {duration}s; consolidate into 1-8 beats."
        )
    elif model == "kling-video-v4_0" and start_frame == "multi_slot" and (duration > 16 or shot_count > 4):
        warnings.append(
            f"OMNI_SHOT_BUDGET: {model} multi_slot works best at <=16s and <=4 cuts (got {duration}s, {shot_count} shots)."
        )

    dense_shots = [s for s in shot_lines if not HOLD_TAG_RE.search(s)]
    if dense_shots:
        avg_shot_len = sum(len(s) for s in dense_shots) / len(dense_shots)
        if avg_shot_len < 380:
            warnings.append(
                f"LOW_SHOT_DENSITY: Non-hold shots average {avg_shot_len:.0f} chars (<380). Add physical/DOF/acoustic detail or tag intentional minimalism with [HOLD]/[SILENCE]."
            )

    # 4. Start-frame collage guard vs multi_slot guard
    logic_open_low = text[: positions.get("[EXECUTION]", len(text))].lower()
    if start_frame == "multi_panel_collage":
        has_guard = any(
            kw in logic_open_low
            for kw in (
                "composite", "reference board", "white studio", "portrait",
                "start frame interpretation", "never animate the portraits",
                "never reproduce the white",
            )
        )
        if not has_guard:
            errors.append(
                "MISSING_COLLAGE_GUARD: multi_panel_collage requires START FRAME INTERPRETATION skipping white portrait panels."
            )
    elif start_frame == "multi_slot":
        if "white studio" in logic_open_low or "reference board" in logic_open_low:
            warnings.append(
                "UNNEEDED_COLLAGE_GUARD_IN_MULTISLOT: multi_slot passes separate images (image_1..N); remove white-background collage guards."
            )

    # 5. Mandatory [LOGIC] craft blocks & language/timbre checks
    logic_sec = ""
    if "[LOGIC]" in positions and "[AESTHETIC]" in positions:
        logic_sec = text[positions["[LOGIC]"] : positions["[AESTHETIC]"]]
    logic_upper = logic_sec.upper()

    for req_logic in ("PERFORMANCE LOGIC", "EDITING LOGIC", "AUDIO MASTERING"):
        if req_logic not in logic_upper:
            errors.append(
                f"MISSING_LOGIC_BLOCK: '{req_logic}' is required in [LOGIC]."
            )

    if SPEECH_RE.search(exec_text):
        if "SPOKEN LANGUAGE LOCK" not in logic_upper and "LANGUAGE LOCK" not in logic_upper:
            errors.append(
                "MISSING_LANGUAGE_LOCK: Dialogue detected, but no 'SPOKEN LANGUAGE LOCK' found in [LOGIC]."
            )
        voice_lines = [
            ln.strip()
            for ln in logic_sec.splitlines()
            if re.search(r"\bVOICE\b|\bVOICE LOCK\b", ln.upper())
        ]
        if not voice_lines:
            errors.append(
                "MISSING_VOICE_LOCK: Dialogue detected, but no '<ROLE> VOICE LOCK:' line found in [LOGIC]."
            )
        else:
            for vl in voice_lines:
                vl_low = vl.lower()
                if len(vl) < 120:
                    errors.append(
                        f"SHALLOW_VOICE_LOCK: '{vl[:55]}...' ({len(vl)} chars < 120); specify all 6 acoustic dimensions."
                    )
                if not any(tk in vl_low for tk in TIMBRE_KEYWORDS):
                    errors.append(
                        f"MISSING_TIMBRE_SPEC: '{vl[:55]}...' lacks vocal timbre/register descriptors (e.g., baritone/alto, raspy/breathy/clear/dry)."
                    )
                if "-accented" in vl_low and "english" not in vl_low:
                    warnings.append(
                        f"ACCENT_LANGUAGE_DRIFT: '{vl[:55]}...' uses '-accented'; ensure target spoken language is locked explicitly."
                    )

    # 5b. Native-video TTS tag leak check & spoken dialogue pacing check
    leaked_tags = sorted(set(TTS_BRACKET_LEAK_RE.findall(exec_text)))
    if leaked_tags:
        errors.append(
            f"TTS_TAG_LEAK_IN_NATIVE_VIDEO: Found raw TTS markup {leaked_tags[:5]} in [EXECUTION]. "
            "Translate physical/vocal beats into [ACT] micro-expressions + natural-language [AUDIO] prose."
        )

    quoted_lines = QUOTED_DIALOGUE_RE.findall(exec_text)
    if quoted_lines and duration > 0:
        total_cjk = sum(len(CJK_CHAR_RE.findall(q)) for q in quoted_lines)
        total_en_words = sum(len(re.findall(r"[A-Za-z']+", q)) for q in quoted_lines)
        est_speech_sec = (total_cjk / 4.2) + (total_en_words / 2.8)
        if est_speech_sec > duration * 0.85:
            warnings.append(
                f"DIALOGUE_OVER_BUDGET: Estimated spoken dialogue (~{est_speech_sec:.1f}s for {total_cjk} CJK chars / "
                f"{total_en_words} EN words) exceeds 85% of {duration}s clip; trim lines or leave breathing room."
            )

    # 6. Conflict pairs (leftover entity/prop check after edits)
    lower_text = text.lower()
    for pair in conflict_pairs:
        if ":" not in pair:
            warnings.append(f"IGNORED_CONFLICT_PAIR: '{pair}' must use 'old_term:new_term' format.")
            continue
        old_term, new_term = [p.strip().lower() for p in pair.split(":", 1)]
        has_old = bool(re.search(rf"\b{re.escape(old_term)}\b", lower_text))
        has_new = bool(re.search(rf"\b{re.escape(new_term)}\b", lower_text))
        if has_old and has_new:
            errors.append(
                f"CONFLICT_TERM: Both '{old_term}' and '{new_term}' appear (possible partial edit leftover)."
            )
        elif has_old and not has_new:
            warnings.append(f"STALE_TERM: Found '{old_term}' without '{new_term}'.")

    lint_hash = hashlib.sha256(raw_bytes if raw_bytes is not None else text.encode("utf-8")).hexdigest()

    return {
        "ok": len(errors) == 0,
        "model": model,
        "lint_hash": lint_hash,
        "char_len": len(text),
        "duration_sec": duration,
        "shot_count": shot_count,
        "hold_shot_count": hold_count,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint a 5-block Kling directorial DSL prompt.")
    parser.add_argument("--file", required=True, help="Path to prompt text file.")
    parser.add_argument("--duration", type=int, default=30, help="Target duration in seconds (default 30s for 4.5 Preview member).")
    parser.add_argument(
        "--model",
        choices=["kling-video-v4_5_preview", "kling-video-v4_0", "kling-video-v4_0_flash"],
        default="kling-video-v4_5_preview",
        help="Target Kling video model (defaults to kling-video-v4_5_preview).",
    )
    parser.add_argument(
        "--start-frame",
        choices=["clean_scene_frame", "multi_panel_collage", "multi_slot", "text_only"],
        default="clean_scene_frame",
        help="Start-frame / reference routing mode.",
    )
    parser.add_argument(
        "--conflict-pair",
        action="append",
        default=[],
        help="Check leftover terms using 'old_term:new_term' (repeatable).",
    )
    args = parser.parse_args()

    prompt_path = Path(args.file)
    if not prompt_path.exists():
        print(json.dumps({"ok": False, "errors": [f"FILE_NOT_FOUND: {prompt_path}"]}, ensure_ascii=False))
        return 2

    raw = prompt_path.read_bytes()
    text = raw.decode("utf-8")
    report = lint_prompt(text, args.duration, args.start_frame, args.conflict_pair, raw_bytes=raw, model=args.model)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
