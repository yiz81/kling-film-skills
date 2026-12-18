#!/usr/bin/env python3
"""Deterministic 3-mode validator for multi-act Continuity_Bible.json."""

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Optional

VISUAL_MUTATION_FIELDS = ("injuries", "restraints", "wardrobe")
CHAR_CONTINUITY_FIELDS = (
    "injuries",
    "restraints",
    "wardrobe",
    "props_held",
    "knowledge",
    "emotion",
)

MODEL_SPECS = {
    "kling-video-v4_5_preview": {
        "min_dur": 3,
        "max_dur": 45,
        "resolutions": {"1080p", "480p"},
        "tools": {"text_to_video", "image_to_video", "draft_to_final_video"},
        "voice_id": False,
    },
    "kling-video-v4_0": {
        "min_dur": 3,
        "max_dur": 30,
        "resolutions": {"1080p", "720p"},
        "tools": {"text_to_video", "image_to_video", "omni_ref_video"},
        "voice_id": True,
    },
    "kling-video-v4_0_flash": {
        "min_dur": 3,
        "max_dur": 20,
        "resolutions": {"720p"},
        "tools": {"text_to_video", "image_to_video", "omni_ref_video"},
        "voice_id": False,
    },
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_path(bible_dir: Path, raw: str) -> Path:
    p = Path(raw)
    return p if p.is_absolute() else (bible_dir / p).resolve()


def compute_input_fingerprint(act: dict, acts_by_no: dict, bible_dir: Path) -> str:
    req = act.get("request", {})
    prompt_raw = req.get("prompt_file", "")
    prompt_hash = ""
    if prompt_raw:
        p = resolve_path(bible_dir, prompt_raw)
        if p.exists():
            prompt_hash = sha256_file(p)

    ff_raw = req.get("first_frame", "")
    ff_hash = ""
    if ff_raw:
        p = resolve_path(bible_dir, ff_raw)
        if p.exists():
            ff_hash = sha256_file(p)

    assets_digest = []
    for a in req.get("assets", []):
        ap = resolve_path(bible_dir, a)
        assets_digest.append(
            {"path": a, "sha256": sha256_file(ap) if ap.exists() else "MISSING"}
        )

    deps_digest = []
    for dep in act.get("depends", []):
        src_no = dep.get("source")
        src_act = acts_by_no.get(src_no, {})
        ver = src_act.get("selected")
        cand = src_act.get("candidates", {}).get(ver, {}) if ver else {}
        deps_digest.append(
            {
                "source": src_no,
                "version": dep.get("version"),
                "selected": ver,
                "frame": bool(dep.get("frame")),
                "frame_hash": cand.get("frame_hash", "") if dep.get("frame") else "",
                "fields": sorted(dep.get("fields", [])),
            }
        )

    payload = {
        "act": act.get("act"),
        "duration_sec": req.get("duration_sec", act.get("duration_sec")),
        "audio": req.get("audio"),
        "in_state": act.get("in_state", {}),
        "prompt_sha256": prompt_hash,
        "first_frame_sha256": ff_hash,
        "assets": assets_digest,
        "depends": sorted(deps_digest, key=lambda d: str(d.get("source"))),
    }
    encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _validate_plan(data: dict, errors: list, warnings: list) -> dict:
    acts = data.get("acts", [])
    expected_num = 1
    acts_by_no = {}

    for act in acts:
        act_no = act.get("act")
        if act_no != expected_num:
            errors.append(f"ACT_SEQUENCE_ERROR: Expected act={expected_num}, got {act_no}.")
        expected_num += 1
        acts_by_no[act_no] = act

        if act.get("updated_reference_required") and not (
            act.get("reference_asset") or act.get("request", {}).get("first_frame")
        ):
            warnings.append(
                f"MISSING_REF_NAME: Act {act_no} sets updated_reference_required=true without reference_asset or first_frame."
            )

        for dep in act.get("depends", []):
            src_no = dep.get("source")
            if src_no not in acts_by_no or src_no >= act_no:
                errors.append(
                    f"INVALID_DEPENDENCY (Act {act_no}): source={src_no} must refer to an earlier act."
                )

    for i in range(1, len(acts)):
        prev_act = acts[i - 1]
        curr_act = acts[i]
        p_no = prev_act.get("act")
        c_no = curr_act.get("act")

        prev_out = prev_act.get("out_state", {})
        curr_in = curr_act.get("in_state", {})
        has_offscreen = bool(curr_act.get("offscreen_transition", "").strip())

        p_tod = prev_out.get("time_of_day")
        c_tod = curr_in.get("time_of_day")
        if p_tod and c_tod and p_tod != c_tod and not has_offscreen:
            errors.append(
                f"STATE_MISMATCH_TIME (Act {p_no}->{c_no}): time_of_day changed '{p_tod}' -> '{c_tod}' without offscreen_transition."
            )

        prev_chars = prev_out.get("characters", {})
        curr_chars = curr_in.get("characters", {})
        prev_in_chars = prev_act.get("in_state", {}).get("characters", {})
        visual_changed_from_prev_in = False

        for role, c_state in curr_chars.items():
            if role in prev_chars:
                p_state = prev_chars[role]
                for field in CHAR_CONTINUITY_FIELDS:
                    if field in p_state or field in c_state:
                        if p_state.get(field) != c_state.get(field) and not has_offscreen:
                            errors.append(
                                f"STATE_MISMATCH_{field.upper()} (Act {p_no}->{c_no}, {role}): "
                                f"out={p_state.get(field)!r} vs in={c_state.get(field)!r} without offscreen_transition."
                            )

            if role in prev_in_chars and role in prev_chars:
                for vf in VISUAL_MUTATION_FIELDS:
                    if prev_in_chars[role].get(vf) != prev_chars[role].get(vf):
                        visual_changed_from_prev_in = True

        new_roles = [r for r in curr_chars if r not in prev_chars]
        if (visual_changed_from_prev_in or new_roles) and not curr_act.get("updated_reference_required"):
            warnings.append(
                f"MISSING_UPDATED_REF (Act {c_no}): Visual state mutated in Act {p_no} or new role {new_roles} introduced, "
                "but updated_reference_required is false."
            )

    return acts_by_no


def _check_secret_leak(data: dict, errors: list) -> None:
    dumped = json.dumps(data, ensure_ascii=False)
    for marker in ("Signature=", "X-Amz-Signature", "access_token=", "uploadTicket"):
        if marker in dumped:
            errors.append(
                f"FORBIDDEN_CREDENTIAL_OR_SIGNED_URL: Found '{marker}' in Continuity_Bible.json; never persist signed URLs or upload tickets."
            )


def _validate_submit_for_act(
    data: dict,
    act: dict,
    acts_by_no: dict,
    bible_dir: Path,
    errors: list,
    warnings: list,
    strict_mcp: bool = False,
) -> str:
    act_no = act.get("act")
    req = act.get("request")
    if not isinstance(req, dict):
        errors.append(f"MISSING_REQUEST (Act {act_no}): 'request' object is required in submit/final mode.")
        return ""

    cands = act.get("candidates", {})
    if strict_mcp:
        if not str(data.get("task_trace_id", "")).strip():
            errors.append(f"MISSING_MCP_TASK_TRACE_ID (Act {act_no}): Top-level UUIDv7 'task_trace_id' is required with --strict-mcp.")
        if not (req.get("tool") and req.get("model") and req.get("resolution")):
            errors.append(f"MISSING_MCP_TOOL_MODEL (Act {act_no}): request.tool, request.model, and request.resolution are required with --strict-mcp.")
        if not str(req.get("authorization_ref", "")).strip():
            errors.append(f"MISSING_MCP_AUTHORIZATION_REF (Act {act_no}): Explicit single-attempt 'request.authorization_ref' is required before MCP submit.")
        if req.get("credits_checked") is not True:
            errors.append(f"MCP_CREDITS_NOT_CHECKED (Act {act_no}): Run sequential query_membership_and_credits and set request.credits_checked=true.")
        for ck, cv in cands.items():
            if isinstance(cv, dict) and cv.get("status") == "outcome_unknown":
                errors.append(
                    f"OUTCOME_UNKNOWN_BLOCK (Act {act_no}, {ck}): Previous ambiguous submission has unknown billing/task state; resolve before re-submitting."
                )
    elif req.get("tool") and not str(req.get("authorization_ref", "")).strip():
        warnings.append(f"MISSING_MCP_AUTHORIZATION_REF (Act {act_no}): Record request.authorization_ref before billable MCP submission.")

    limits = data.get("limits", {})
    max_dur = limits.get("max_duration_sec", 45)
    max_assets = limits.get("max_assets", 4)
    dur = req.get("duration_sec", act.get("duration_sec", 0))
    if dur > max_dur or dur <= 0:
        errors.append(f"DURATION_OUT_OF_LIMIT (Act {act_no}): duration_sec={dur} exceeds limit (1..{max_dur}).")

    model_id = req.get("model") or data.get("target_model", "")
    tool_id = req.get("tool", "")
    res_val = req.get("resolution", "")
    if model_id in MODEL_SPECS:
        mspec = MODEL_SPECS[model_id]
        if dur < mspec["min_dur"] or dur > mspec["max_dur"]:
            errors.append(
                f"MODEL_DURATION_EXCEEDED (Act {act_no}, {model_id}): duration_sec={dur} outside {mspec['min_dur']}..{mspec['max_dur']}s."
            )
        if res_val and res_val not in mspec["resolutions"]:
            errors.append(
                f"UNSUPPORTED_MODEL_RESOLUTION (Act {act_no}, {model_id}): resolution={res_val!r} not in {sorted(mspec['resolutions'])}."
            )
        if tool_id and tool_id not in mspec["tools"]:
            errors.append(
                f"UNSUPPORTED_MODEL_TOOL (Act {act_no}, {model_id}): tool={tool_id!r} not in {sorted(mspec['tools'])}."
            )
        if not mspec["voice_id"] and ("VOICE_ID" in req.get("input_types", []) or req.get("voice_ids")):
            errors.append(
                f"UNSUPPORTED_VOICE_ID_MODEL (Act {act_no}, {model_id}): VOICE_ID binding is not supported on this model."
            )

    assets = req.get("assets", [])
    if len(assets) > max_assets:
        errors.append(f"ASSETS_OVER_LIMIT (Act {act_no}): {len(assets)} assets exceed max_assets={max_assets}.")
    for asset_raw in assets:
        if not resolve_path(bible_dir, asset_raw).exists():
            errors.append(f"ASSET_NOT_FOUND (Act {act_no}): {asset_raw}")

    prompt_raw = req.get("prompt_file", "")
    lint_hash = req.get("lint_hash", "")
    if not prompt_raw:
        errors.append(f"MISSING_PROMPT_FILE (Act {act_no}): request.prompt_file is required.")
    else:
        prompt_path = resolve_path(bible_dir, prompt_raw)
        if not prompt_path.exists():
            errors.append(f"PROMPT_FILE_NOT_FOUND (Act {act_no}): {prompt_raw}")
        else:
            actual_lint_hash = sha256_file(prompt_path)
            if not lint_hash:
                errors.append(f"MISSING_LINT_HASH (Act {act_no}): Run lint_director_prompt.py and record request.lint_hash.")
            elif lint_hash != actual_lint_hash:
                errors.append(
                    f"LINT_HASH_MISMATCH (Act {act_no}): prompt_file modified after lint "
                    f"(recorded={lint_hash[:12]}, actual={actual_lint_hash[:12]})."
                )

    ff_raw = req.get("first_frame", "")
    ff_hash = req.get("first_frame_sha256", "")
    if ff_raw:
        ff_path = resolve_path(bible_dir, ff_raw)
        if not ff_path.exists():
            errors.append(f"FIRST_FRAME_NOT_FOUND (Act {act_no}): {ff_raw}")
        else:
            actual_ff_hash = sha256_file(ff_path)
            if ff_hash and ff_hash != actual_ff_hash:
                errors.append(
                    f"FIRST_FRAME_HASH_MISMATCH (Act {act_no}): recorded={ff_hash[:12]} vs actual={actual_ff_hash[:12]}."
                )
            elif not ff_hash:
                warnings.append(f"MISSING_FIRST_FRAME_HASH (Act {act_no}): Record request.first_frame_sha256 for tamper detection.")
    elif act.get("updated_reference_required"):
        if tool_id == "omni_ref_video" and len(assets) >= 1:
            pass  # omni_ref_video multi_slot uses separate clean image_1..N assets instead of a single collage first_frame
        else:
            errors.append(f"MISSING_FIRST_FRAME (Act {act_no}): updated_reference_required=true requires request.first_frame (or omni_ref_video assets).")

    # Upstream dependency checks
    has_offscreen = bool(act.get("offscreen_transition", "").strip())
    curr_in_chars = act.get("in_state", {}).get("characters", {})

    for dep in act.get("depends", []):
        src_no = dep.get("source")
        src_act = acts_by_no.get(src_no)
        if not src_act:
            continue

        sel = src_act.get("selected")
        if not sel:
            errors.append(f"UPSTREAM_NOT_SELECTED (Act {act_no} <- Act {src_no}): Upstream act has no 'selected' candidate.")
            continue

        if dep.get("version") != sel:
            errors.append(
                f"UPSTREAM_VERSION_MISMATCH (Act {act_no} <- Act {src_no}): "
                f"depends.version={dep.get('version')!r} != upstream selected={sel!r}."
            )

        cand = src_act.get("candidates", {}).get(sel)
        if not isinstance(cand, dict):
            errors.append(f"UPSTREAM_CANDIDATE_MISSING (Act {act_no} <- Act {src_no}): candidate {sel!r} missing.")
            continue

        if cand.get("passed") is not True or not str(cand.get("review", "")).strip():
            errors.append(
                f"UPSTREAM_NOT_PASSED (Act {act_no} <- Act {src_no}): selected {sel!r} lacks passed=true and non-empty review."
            )

        # Verify tracked fields against upstream candidate's realized out_state (or planned out_state)
        src_out_chars = (cand.get("out_state") or src_act.get("out_state", {})).get("characters", {})
        for field in dep.get("fields", []):
            for role, c_state in curr_in_chars.items():
                if role in src_out_chars and not has_offscreen:
                    if src_out_chars[role].get(field) != c_state.get(field):
                        errors.append(
                            f"DEPENDENCY_FIELD_MISMATCH (Act {act_no} <- Act {src_no}, {role}.{field}): "
                            f"upstream={src_out_chars[role].get(field)!r} vs in_state={c_state.get(field)!r}."
                        )

        # Verify frame dependency
        if dep.get("frame"):
            if not ff_raw:
                errors.append(
                    f"MISSING_TAIL_FRAME_INPUT (Act {act_no} <- Act {src_no}): depends.frame=true requires request.first_frame."
                )
            src_frame = cand.get("frame", "")
            src_frame_hash = cand.get("frame_hash", "")
            if not src_frame or not src_frame_hash:
                errors.append(
                    f"UPSTREAM_FRAME_MISSING (Act {act_no} <- Act {src_no}): Upstream selected candidate missing frame or frame_hash."
                )
            else:
                src_frame_path = resolve_path(bible_dir, src_frame)
                if not src_frame_path.exists():
                    errors.append(f"UPSTREAM_FRAME_NOT_FOUND (Act {act_no} <- Act {src_no}): {src_frame}")
                else:
                    actual_src_frame_hash = sha256_file(src_frame_path)
                    if actual_src_frame_hash != src_frame_hash:
                        errors.append(
                            f"UPSTREAM_FRAME_HASH_MISMATCH (Act {act_no} <- Act {src_no}): "
                            f"recorded={src_frame_hash[:12]} vs actual={actual_src_frame_hash[:12]}."
                        )
            expected_fh = dep.get("expected_frame_hash")
            if expected_fh and src_frame_hash and expected_fh != src_frame_hash:
                errors.append(
                    f"UPSTREAM_FRAME_REBOUND (Act {act_no} <- Act {src_no}): "
                    f"depends.expected_frame_hash={expected_fh[:12]} != upstream frame_hash={src_frame_hash[:12]}."
                )

    return compute_input_fingerprint(act, acts_by_no, bible_dir)


def _validate_final_for_act(
    act: dict,
    expected_fp: str,
    bible_dir: Path,
    errors: list,
    strict_mcp: bool = False,
) -> None:
    act_no = act.get("act")
    sel = act.get("selected")
    cands = act.get("candidates", {})
    if not sel or sel not in cands:
        errors.append(f"MISSING_SELECTED_CANDIDATE (Act {act_no}): Set 'selected' to a valid key in 'candidates'.")
        return

    cand = cands[sel]
    if strict_mcp and not str(cand.get("generation_id", "")).strip():
        errors.append(f"MISSING_MCP_GENERATION_ID (Act {act_no}, {sel}): Record returned 'generation_id' with --strict-mcp.")
    if cand.get("passed") is not True:
        errors.append(f"CANDIDATE_NOT_PASSED (Act {act_no}, {sel}): passed must be true.")
    if not str(cand.get("review", "")).strip():
        errors.append(f"MISSING_QA_SIGN_OFF (Act {act_no}, {sel}): Non-empty human/multimodal 'review' note is required.")

    video_raw = cand.get("video", "")
    video_hash = cand.get("video_hash", "")
    if not video_raw or not video_hash:
        errors.append(f"MISSING_VIDEO_RECORD (Act {act_no}, {sel}): Both 'video' and 'video_hash' are required.")
    else:
        vp = resolve_path(bible_dir, video_raw)
        if not vp.exists():
            errors.append(f"VIDEO_NOT_FOUND (Act {act_no}, {sel}): {video_raw}")
        else:
            actual_vh = sha256_file(vp)
            if actual_vh != video_hash:
                errors.append(
                    f"VIDEO_HASH_MISMATCH (Act {act_no}, {sel}): recorded={video_hash[:12]} vs actual={actual_vh[:12]}."
                )

    frame_raw = cand.get("frame", "")
    frame_hash = cand.get("frame_hash", "")
    if frame_raw or frame_hash:
        if not frame_raw or not frame_hash:
            errors.append(f"INCOMPLETE_FRAME_RECORD (Act {act_no}, {sel}): Provide both 'frame' and 'frame_hash'.")
        else:
            fp_path = resolve_path(bible_dir, frame_raw)
            if not fp_path.exists():
                errors.append(f"CANDIDATE_FRAME_NOT_FOUND (Act {act_no}, {sel}): {frame_raw}")
            else:
                actual_fh = sha256_file(fp_path)
                if actual_fh != frame_hash:
                    errors.append(
                        f"CANDIDATE_FRAME_HASH_MISMATCH (Act {act_no}, {sel}): recorded={frame_hash[:12]} vs actual={actual_fh[:12]}."
                    )

    cand_fp = cand.get("fingerprint", "")
    if not cand_fp:
        errors.append(f"MISSING_INPUT_FINGERPRINT (Act {act_no}, {sel}): Record candidate 'fingerprint' from submit output.")
    elif expected_fp and cand_fp != expected_fp:
        errors.append(
            f"INPUT_FINGERPRINT_MISMATCH (Act {act_no}, {sel}): inputs changed after render "
            f"(candidate={cand_fp[:12]} vs current={expected_fp[:12]})."
        )

    cand_out = cand.get("out_state")
    if cand_out is not None and cand_out != act.get("out_state"):
        errors.append(
            f"CANDIDATE_OUT_STATE_MISMATCH (Act {act_no}, {sel}): candidate.out_state differs from planned act.out_state."
        )


def validate_bible(
    data: dict,
    bible_dir: Path,
    mode: str = "plan",
    target_act: Optional[int] = None,
    strict_mcp: bool = False,
) -> dict:
    errors = []
    warnings = []

    _check_secret_leak(data, errors)

    acts = data.get("acts", [])
    if not acts:
        return {"ok": False, "mode": mode, "errors": ["EMPTY_ACTS: 'acts' array is empty."], "warnings": []}

    acts_by_no = _validate_plan(data, errors, warnings)
    fingerprints = {}

    if mode in ("submit", "final"):
        if target_act is not None:
            if target_act not in acts_by_no:
                errors.append(f"TARGET_ACT_NOT_FOUND: act={target_act} not in bible.")
                selected_acts = []
            else:
                selected_acts = [acts_by_no[target_act]]
        else:
            selected_acts = acts

        for act in selected_acts:
            fp = _validate_submit_for_act(data, act, acts_by_no, bible_dir, errors, warnings, strict_mcp=strict_mcp)
            fingerprints[str(act.get("act"))] = fp
            if mode == "final":
                _validate_final_for_act(act, fp, bible_dir, errors, strict_mcp=strict_mcp)

    result = {
        "ok": len(errors) == 0,
        "mode": mode,
        "act_count": len(acts),
        "errors": errors,
        "warnings": warnings,
    }
    if fingerprints:
        result["fingerprints"] = fingerprints
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate cross-act Continuity_Bible.json.")
    parser.add_argument("--file", required=True, help="Path to Continuity_Bible.json.")
    parser.add_argument(
        "--mode",
        choices=("plan", "submit", "final"),
        default="plan",
        help="plan: structure & handoff check; submit: pre-render hash & upstream check; final: post-render QA & fingerprint check.",
    )
    parser.add_argument("--act", type=int, default=None, help="Specific act number to validate in submit/final mode.")
    parser.add_argument(
        "--strict-mcp",
        action="store_true",
        help="Enforce Kling MCP product gates (task_trace_id, tool/model/resolution, authorization_ref, credits_checked, generation_id).",
    )
    args = parser.parse_args()

    path = Path(args.file).resolve()
    if not path.exists():
        print(json.dumps({"ok": False, "errors": [f"FILE_NOT_FOUND: {path}"]}, ensure_ascii=False))
        return 2

    data = json.loads(path.read_text(encoding="utf-8"))
    result = validate_bible(data, path.parent, mode=args.mode, target_act=args.act, strict_mcp=args.strict_mcp)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
