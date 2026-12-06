#!/usr/bin/env python3
"""Deterministic image & style-pack helper utilities for image-style-studio.

Requires only Python 3 standard library + Pillow (`pip install pillow`) for image commands.
`list-styles` works with Python 3 standard library alone.
"""

from __future__ import annotations

import argparse
import collections
import json
import os
import sys
from pathlib import Path

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def parse_frontmatter(md_path: Path) -> dict[str, str]:
    """Parse simple key: value YAML frontmatter from a style.md file."""
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    meta: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta


def cmd_list_styles(args: argparse.Namespace) -> int:
    styles_dir = Path(args.styles_dir).resolve()
    if not styles_dir.is_dir():
        print(json.dumps({"error": f"Styles directory not found: {styles_dir}"}))
        return 1

    packs = []
    for entry in sorted(styles_dir.iterdir()):
        if not entry.is_dir() or entry.name.startswith("_") or entry.name.startswith("."):
            continue
        style_md = entry / "style.md"
        if not style_md.is_file():
            continue
        meta = parse_frontmatter(style_md)
        ref_rel = meta.get("reference_image", "")
        ref_path = (entry / ref_rel).resolve() if ref_rel else None
        if not ref_path or not ref_path.is_file():
            # Fallback: find any ref.* image in the pack directory
            ref_path = next(
                (p for p in sorted(entry.iterdir()) if p.stem == "ref" and p.suffix.lower() in IMAGE_EXTS),
                None,
            )
        packs.append(
            {
                "id": meta.get("id", entry.name),
                "display_name": meta.get("display_name", entry.name),
                "output_folder": meta.get("output_folder", f"style_{entry.name}"),
                "filename_suffix": meta.get("filename_suffix", f"-{entry.name}"),
                "default_aspect": meta.get("default_aspect", "1:1"),
                "style_md": str(style_md),
                "reference_image": str(ref_path) if ref_path else None,
                "reference_exists": bool(ref_path and ref_path.is_file()),
            }
        )

    print(json.dumps({"count": len(packs), "styles": packs}, ensure_ascii=False, indent=2))
    return 0


def _require_pillow():
    try:
        from PIL import Image, ImageDraw  # noqa: F401
    except ImportError:
        print("Error: Pillow is required. Install via: pip install pillow", file=sys.stderr)
        sys.exit(2)


def cmd_inspect(args: argparse.Namespace) -> int:
    _require_pillow()
    from PIL import Image

    target = Path(args.target).resolve()
    files: list[Path] = []
    if target.is_file():
        files = [target]
    elif target.is_dir():
        files = [p for p in sorted(target.iterdir()) if p.is_file() and p.suffix.lower() in IMAGE_EXTS]
    else:
        print(json.dumps({"error": f"Path not found: {target}"}))
        return 1

    results = []
    for p in files:
        with Image.open(p) as im:
            w, h = im.size
            results.append(
                {
                    "file": p.name,
                    "path": str(p),
                    "width": w,
                    "height": h,
                    "mode": im.mode,
                    "format": im.format,
                    "size_kb": round(p.stat().st_size / 1024, 1),
                    "low_res_hint": min(w, h) < 800,
                }
            )

    print(json.dumps({"count": len(results), "images": results}, ensure_ascii=False, indent=2))
    return 0


def cmd_to_png(args: argparse.Namespace) -> int:
    _require_pillow()
    from PIL import Image

    src = Path(args.input).resolve()
    dst = Path(args.output).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        out_im = im.convert("RGBA") if "A" in im.getbands() else im.convert("RGB")
        out_im.save(dst, format="PNG")
        print(json.dumps({"saved": str(dst), "width": out_im.width, "height": out_im.height, "mode": out_im.mode}))
    return 0


def cmd_pad_margin(args: argparse.Namespace) -> int:
    _require_pillow()
    from PIL import Image

    src = Path(args.image).resolve()
    dst = Path(args.out).resolve() if args.out else src
    with Image.open(src) as im:
        rgb = im.convert("RGB")
        w, h = rgb.size
        pad_x = int(round(w * args.ratio))
        pad_y = int(round(h * args.ratio))
        canvas = Image.new("RGB", (w + 2 * pad_x, h + 2 * pad_y), (255, 255, 255))
        canvas.paste(rgb, (pad_x, pad_y))
        resample = Image.NEAREST if args.nearest else Image.LANCZOS
        out_im = canvas.resize((w, h), resample)
        if dst.suffix.lower() == ".png":
            out_im.save(dst, format="PNG")
        else:
            out_im.save(dst, quality=96)
        print(json.dumps({"saved": str(dst), "width": w, "height": h, "nearest": args.nearest}))
    return 0


def cmd_remove_white_bg(args: argparse.Namespace) -> int:
    """Flood-fill remove contiguous near-white background starting from all image borders.

    Preserves interior white areas (white bellies, clothes, sclera, reflections).
    """
    _require_pillow()
    from PIL import Image

    src = Path(args.input).resolve()
    dst = Path(args.output).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    thr = args.threshold

    with Image.open(src) as im:
        rgba = im.convert("RGBA")
        w, h = rgba.size
        px = rgba.load()

        def is_bg(x: int, y: int) -> bool:
            r, g, b, a = px[x, y]
            return a == 0 or (r >= thr and g >= thr and b >= thr)

        visited = bytearray(w * h)
        queue: collections.deque[tuple[int, int]] = collections.deque()

        for x in range(w):
            for y in (0, h - 1):
                if is_bg(x, y) and not visited[y * w + x]:
                    visited[y * w + x] = 1
                    queue.append((x, y))
        for y in range(h):
            for x in (0, w - 1):
                if is_bg(x, y) and not visited[y * w + x]:
                    visited[y * w + x] = 1
                    queue.append((x, y))

        removed = 0
        while queue:
            cx, cy = queue.popleft()
            r, g, b, _ = px[cx, cy]
            px[cx, cy] = (r, g, b, 0)
            removed += 1
            for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                if 0 <= nx < w and 0 <= ny < h:
                    idx = ny * w + nx
                    if not visited[idx] and is_bg(nx, ny):
                        visited[idx] = 1
                        queue.append((nx, ny))

        rgba.save(dst, format="PNG")
        print(json.dumps({"saved": str(dst), "width": w, "height": h, "transparent_pixels": removed}))
    return 0


def cmd_make_grid(args: argparse.Namespace) -> int:
    _require_pillow()
    from PIL import Image, ImageDraw

    src_dir = Path(args.input_dir).resolve()
    out_path = Path(args.output).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    files = [p for p in sorted(src_dir.iterdir()) if p.is_file() and p.suffix.lower() in IMAGE_EXTS]
    if not files:
        print(json.dumps({"error": f"No images found in {src_dir}"}))
        return 1

    cols = max(1, args.cols)
    cell = args.cell
    pad = 16
    label_h = 28
    rows = (len(files) + cols - 1) // cols

    sheet = Image.new(
        "RGB",
        (cols * cell + (cols + 1) * pad, rows * (cell + label_h) + (rows + 1) * pad),
        (245, 246, 248),
    )
    draw = ImageDraw.Draw(sheet)

    for idx, p in enumerate(files):
        r, c = divmod(idx, cols)
        x = pad + c * (cell + pad)
        y = pad + r * (cell + label_h + pad)
        with Image.open(p) as im:
            tile = im.convert("RGB").resize((cell, cell), Image.LANCZOS)
        sheet.paste(tile, (x, y))
        draw.text((x + 6, y + cell + 6), p.stem[:36], fill=(40, 40, 40))

    if out_path.suffix.lower() == ".png":
        sheet.save(out_path, format="PNG")
    else:
        sheet.save(out_path, quality=94)

    print(json.dumps({"saved": str(out_path), "count": len(files), "grid": f"{cols}x{rows}"}))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Image Style Studio helper utilities")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list-styles", help="Discover all style packs in styles/")
    p_list.add_argument("styles_dir", nargs="?", default="./styles")
    p_list.set_defaults(func=cmd_list_styles)

    p_insp = sub.add_parser("inspect", help="Inspect image dimensions, format, and size")
    p_insp.add_argument("target", help="Image file or directory")
    p_insp.set_defaults(func=cmd_inspect)

    p_png = sub.add_parser("to-png", help="Convert an image to lossless PNG")
    p_png.add_argument("input")
    p_png.add_argument("output")
    p_png.set_defaults(func=cmd_to_png)

    p_pad = sub.add_parser("pad-margin", help="Add uniform white margin and resize back")
    p_pad.add_argument("image")
    p_pad.add_argument("--out", default=None, help="Optional output path (defaults to in-place)")
    p_pad.add_argument("--ratio", type=float, default=0.14, help="Padding ratio per side (default 0.14)")
    p_pad.add_argument("--nearest", action="store_true", help="Use NEAREST resampling for crisp pixel art")
    p_pad.set_defaults(func=cmd_pad_margin)

    p_rmbg = sub.add_parser("remove-white-bg", help="Border flood-fill pure-white background removal to PNG")
    p_rmbg.add_argument("input")
    p_rmbg.add_argument("output")
    p_rmbg.add_argument("--threshold", type=int, default=245, help="RGB channel threshold (default 245)")
    p_rmbg.set_defaults(func=cmd_remove_white_bg)

    p_grid = sub.add_parser("make-grid", help="Build a labeled contact-sheet preview grid")
    p_grid.add_argument("input_dir")
    p_grid.add_argument("output")
    p_grid.add_argument("--cols", type=int, default=4)
    p_grid.add_argument("--cell", type=int, default=320)
    p_grid.set_defaults(func=cmd_make_grid)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
