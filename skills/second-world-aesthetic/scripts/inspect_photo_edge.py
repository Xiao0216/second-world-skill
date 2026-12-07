#!/usr/bin/env python3
"""Inspect an input photograph's 1:1 boundary geometry for 'The Second World' (第二个世界)
and optionally build a pixel-exact 3:4 half-photo / half-ivory-paper base canvas.

Works with Pillow (preferred) or falls back cleanly to ffmpeg + stdlib PPM parsing.

Examples:
  python3 inspect_photo_edge.py --input photo.jpg --json
  python3 inspect_photo_edge.py --input photo.jpg --crop-bottom 0.12 --prepare-canvas base_3x4.png --json
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import shutil
import subprocess
import tempfile
from pathlib import Path


def _pick_bin(name: str) -> str:
    for cand in [f"/usr/bin/{name}", shutil.which(name) or ""]:
        if cand and os.path.exists(cand):
            try:
                r = subprocess.run([cand, "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                if r.returncode == 0:
                    return cand
            except OSError:
                pass
    return name


def _load_rgb_grid(path: Path, target_w: int = 360) -> tuple[int, int, int, int, list[list[tuple[int, int, int]]]]:
    """Return (orig_w, orig_h, grid_w, grid_h, rows_of_rgb)."""
    try:
        from PIL import Image, ImageOps  # type: ignore
        with Image.open(path) as im_raw:
            im = ImageOps.exif_transpose(im_raw).convert("RGB")
            orig_w, orig_h = im.size
            grid_h = max(32, int(round(orig_h * (target_w / max(orig_w, 1)))))
            small = im.resize((target_w, grid_h), Image.Resampling.BILINEAR)
            px = list(small.getdata())
            rows = [px[r * target_w:(r + 1) * target_w] for r in range(grid_h)]
            return orig_w, orig_h, target_w, grid_h, rows
    except ImportError:
        ffmpeg = _pick_bin("ffmpeg")
        ffprobe = _pick_bin("ffprobe")
        pr = subprocess.run(
            [ffprobe, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "json", str(path)],
            capture_output=True, text=True, check=True
        )
        st = json.loads(pr.stdout)["streams"][0]
        orig_w, orig_h = int(st["width"]), int(st["height"])
        with tempfile.NamedTemporaryFile(suffix=".ppm", delete=False) as tf:
            ppm_path = tf.name
        try:
            subprocess.run(
                [ffmpeg, "-y", "-i", str(path), "-vf", f"scale={target_w}:-1", "-frames:v", "1", ppm_path],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True
            )
            data = Path(ppm_path).read_bytes()
            idx = 0
            tokens: list[bytes] = []
            while len(tokens) < 4:
                while idx < len(data) and data[idx:idx + 1] in (b" ", b"\t", b"\r", b"\n"):
                    idx += 1
                if data[idx:idx + 1] == b"#":
                    while idx < len(data) and data[idx:idx + 1] != b"\n":
                        idx += 1
                    continue
                start = idx
                while idx < len(data) and data[idx:idx + 1] not in (b" ", b"\t", b"\r", b"\n"):
                    idx += 1
                tokens.append(data[start:idx])
            idx += 1  # single whitespace after maxval
            gw, gh = int(tokens[1]), int(tokens[2])
            raw = data[idx:]
            rows = []
            pos = 0
            for _ in range(gh):
                row = []
                for _ in range(gw):
                    row.append((raw[pos], raw[pos + 1], raw[pos + 2]))
                    pos += 3
                rows.append(row)
            return orig_w, orig_h, gw, gh, rows
        finally:
            if os.path.exists(ppm_path):
                os.remove(ppm_path)


def _rgb_to_hex(rgb: tuple[float, float, float]) -> str:
    return "#{:02X}{:02X}{:02X}".format(
        max(0, min(255, int(round(rgb[0])))),
        max(0, min(255, int(round(rgb[1])))),
        max(0, min(255, int(round(rgb[2])))),
    )


def analyze_boundary(rows: list[list[tuple[int, int, int]]], crop_bottom: float) -> dict:
    gh = len(rows)
    gw = len(rows[0])
    usable_h = max(16, int(round(gh * (1.0 - max(0.0, min(0.45, crop_bottom))))))
    band_start = max(0, usable_h - max(6, int(round(usable_h * 0.12))))
    band = rows[band_start:usable_h]

    bins = 12
    bin_scores = []
    bin_colors = []
    for b in range(bins):
        x0 = int(round(b * gw / bins))
        x1 = max(x0 + 1, int(round((b + 1) * gw / bins)))
        grad_sum = 0.0
        cnt = 0
        r_acc = g_acc = b_acc = 0.0
        for y in range(len(band)):
            row = band[y]
            for x in range(x0, x1):
                r, g, bl = row[x]
                r_acc += r; g_acc += g; b_acc += bl
                if x + 1 < gw:
                    rn, gn, bn = row[x + 1]
                    grad_sum += abs(r - rn) + abs(g - gn) + abs(bl - bn)
                if y + 1 < len(band):
                    rd, gd, bd = band[y + 1][x]
                    grad_sum += (abs(r - rd) + abs(g - gd) + abs(bl - bd)) * 0.7
                cnt += 1
        avg_rgb = (r_acc / max(cnt, 1), g_acc / max(cnt, 1), b_acc / max(cnt, 1))
        bin_scores.append(round(grad_sum / max(cnt, 1), 2))
        bin_colors.append(_rgb_to_hex(avg_rgb))

    max_sc = max(bin_scores) or 1.0
    hotzones = []
    for i, sc in enumerate(bin_scores):
        if sc >= max_sc * 0.58:
            hotzones.append({
                "x_range_pct": f"{int(round(i * 100 / bins))}%-{int(round((i + 1) * 100 / bins))}%",
                "edge_energy": sc,
                "boundary_hex": bin_colors[i],
            })

    return {
        "equator_row_ratio": round(usable_h / gh, 3),
        "twelve_bin_edge_energy": bin_scores,
        "twelve_bin_hex": bin_colors,
        "recommended_crossing_zones": hotzones,
    }


def build_base_canvas(input_path: Path, out_path: Path, crop_bottom: float, width: int = 1200) -> dict:
    """Create a 3:4 canvas: top 50% (3:2) faithful original photo crop, bottom 50% (3:2) textured #F6F1E5 ivory paper."""
    height = int(round(width * 4 / 3))
    half_h = height // 2  # width : half_h == 3 : 2!
    out_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        from PIL import Image, ImageOps  # type: ignore
        with Image.open(input_path) as im_raw:
            im = ImageOps.exif_transpose(im_raw).convert("RGB")
            ow, oh = im.size
            usable_oh = max(32, int(round(oh * (1.0 - max(0.0, min(0.45, crop_bottom))))))
            im = im.crop((0, 0, ow, usable_oh))
            # Center-crop/fit to exact 3:2 (width x half_h), anchored to bottom so bottom-edge structure is preserved!
            target_ratio = width / half_h  # 1.5
            cur_ratio = im.width / im.height
            if cur_ratio > target_ratio:
                new_w = int(round(im.height * target_ratio))
                left = (im.width - new_w) // 2
                im = im.crop((left, 0, left + new_w, im.height))
            elif cur_ratio < target_ratio:
                new_h = int(round(im.width / target_ratio))
                # Keep bottom portion so crossing structure touches equator!
                top = max(0, im.height - new_h)
                im = im.crop((0, top, im.width, top + new_h))
            top_half = im.resize((width, half_h), Image.Resampling.LANCZOS)

            canvas = Image.new("RGB", (width, height), (246, 241, 229))
            canvas.paste(top_half, (0, 0))

            # Subtle deterministic cotton-paper grain on lower ivory half
            rng = random.Random(42)
            px = canvas.load()
            for y in range(half_h, height):
                for x in range(width):
                    d = rng.randint(-3, 3)
                    px[x, y] = (
                        max(0, min(255, 246 + d)),
                        max(0, min(255, 241 + d)),
                        max(0, min(255, 229 + d)),
                    )
            canvas.save(out_path, quality=95)
            return {"canvas_path": str(out_path.resolve()), "canvas_size": f"{width}x{height}", "engine": "pillow"}
    except ImportError:
        ffmpeg = _pick_bin("ffmpeg")
        keep_ratio = 1.0 - max(0.0, min(0.45, crop_bottom))
        vf = (
            f"crop=iw:ih*{keep_ratio:.4f}:0:0,"
            f"scale={width}:{half_h}:force_original_aspect_ratio=increase,"
            f"crop={width}:{half_h}:(iw-{width})/2:ih-{half_h},"
            f"pad={width}:{height}:0:0:#F6F1E5"
        )
        subprocess.run(
            [ffmpeg, "-y", "-i", str(input_path), "-vf", vf, "-frames:v", "1", str(out_path)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True
        )
        return {"canvas_path": str(out_path.resolve()), "canvas_size": f"{width}x{height}", "engine": "ffmpeg"}


def main() -> None:
    ap = argparse.ArgumentParser(description="Inspect 1:1 equator geometry and prepare 3:4 Second World base canvas.")
    ap.add_argument("--input", "-i", required=True, help="Path to original input photograph")
    ap.add_argument("--crop-bottom", type=float, default=0.0, help="Fraction (0.0-0.45) to trim from bottom before 1:1 equator")
    ap.add_argument("--prepare-canvas", default=None, help="Optional output path for 3:4 half-photo / half-ivory base PNG/JPG")
    ap.add_argument("--width", type=int, default=1200, help="Output width for --prepare-canvas (height = width * 4/3)")
    ap.add_argument("--json", action="store_true", help="Print structured JSON output")
    args = ap.parse_args()

    in_path = Path(args.input).expanduser().resolve()
    if not in_path.is_file():
        raise SystemExit(f"Input file not found: {in_path}")

    ow, oh, gw, gh, rows = _load_rgb_grid(in_path)
    boundary = analyze_boundary(rows, args.crop_bottom)
    report: dict = {
        "input": str(in_path),
        "original_size": f"{ow}x{oh}",
        "original_aspect": round(ow / max(oh, 1), 3),
        "target_upper_half_aspect": 1.5,
        "crop_bottom": args.crop_bottom,
        "boundary_analysis": boundary,
    }
    if args.prepare_canvas:
        out_p = Path(args.prepare_canvas).expanduser()
        report["prepared_canvas"] = build_base_canvas(in_path, out_p, args.crop_bottom, args.width)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Input: {report['input']} ({report['original_size']}, aspect={report['original_aspect']})")
        print("Recommended 1:1 equator crossing hotzones:")
        for hz in boundary["recommended_crossing_zones"]:
            print(f"  - X {hz['x_range_pct']}: energy={hz['edge_energy']} color={hz['boundary_hex']}")
        if "prepared_canvas" in report:
            print(f"Prepared 3:4 base canvas: {report['prepared_canvas']['canvas_path']} ({report['prepared_canvas']['canvas_size']})")


if __name__ == "__main__":
    main()
