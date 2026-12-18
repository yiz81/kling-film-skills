#!/usr/bin/env python3
"""Deterministic 1888x1072 (862:485) multi-panel collage composer for single-slot I2V."""

import argparse
import hashlib
import json
import sys
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    Image = None


def fit_panel(img_path: Path, box_w: int, box_h: int, mode: str = "contain", bg=(255, 255, 255)) -> "Image.Image":
    with Image.open(img_path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        if mode == "cover":
            return ImageOps.fit(im, (box_w, box_h), method=Image.Resampling.LANCZOS)
        contained = ImageOps.contain(im, (box_w, box_h), method=Image.Resampling.LANCZOS)
        canvas = Image.new("RGB", (box_w, box_h), bg)
        ox = (box_w - contained.width) // 2
        oy = (box_h - contained.height) // 2
        canvas.paste(contained, (ox, oy))
        return canvas


def build_collage(spec: dict, out_path: Path) -> dict:
    if Image is None:
        return {
            "ok": False,
            "error": "MISSING_PILLOW: Python package 'Pillow' is required. Install with: pip install pillow",
        }

    width = int(spec.get("width", 1888))
    height = int(spec.get("height", 1072))
    gap = int(spec.get("gap", 8))
    bg_color = tuple(spec.get("background", [255, 255, 255]))
    panels = spec.get("panels", [])

    if not panels:
        return {"ok": False, "error": "EMPTY_PANELS: spec['panels'] must contain at least one panel."}

    canvas = Image.new("RGB", (width, height), bg_color)
    placed = []

    for idx, p in enumerate(panels):
        src = Path(p["image"])
        if not src.exists():
            return {"ok": False, "error": f"IMAGE_NOT_FOUND: panel[{idx}] -> {src}"}

        # Normalized coordinates [x, y, w, h] in 0..1
        nx, ny, nw, nh = p["box"]
        x1 = int(round(nx * width))
        y1 = int(round(ny * height))
        x2 = int(round((nx + nw) * width))
        y2 = int(round((ny + nh) * height))

        pad_left = gap // 2 if nx > 0 else 0
        pad_right = gap - (gap // 2) if (nx + nw) < 1 else 0
        pad_top = gap // 2 if ny > 0 else 0
        pad_bottom = gap - (gap // 2) if (ny + nh) < 1 else 0

        px = x1 + pad_left
        py = y1 + pad_top
        pw = max(16, (x2 - x1) - pad_left - pad_right)
        ph = max(16, (y2 - y1) - pad_top - pad_bottom)

        mode = p.get("fit", "contain")
        panel_img = fit_panel(src, pw, ph, mode=mode, bg=bg_color)
        canvas.paste(panel_img, (px, py))
        placed.append({"label": p.get("label", f"panel_{idx}"), "px_box": [px, py, pw, ph], "fit": mode})

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="PNG")
    out_sha256 = hashlib.sha256(out_path.read_bytes()).hexdigest()
    return {
        "ok": True,
        "output": str(out_path),
        "output_sha256": out_sha256,
        "dimensions": [width, height],
        "aspect_ratio": f"{width}:{height}",
        "panels_placed": placed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compose a standardized multi-panel start-frame collage PNG.")
    parser.add_argument("--spec", required=True, help="JSON file defining width, height, and normalized panels.")
    parser.add_argument("--out", required=True, help="Output PNG path.")
    args = parser.parse_args()

    spec_path = Path(args.spec)
    if not spec_path.exists():
        print(json.dumps({"ok": False, "error": f"SPEC_NOT_FOUND: {spec_path}"}, ensure_ascii=False))
        return 2

    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    result = build_collage(spec, Path(args.out))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
