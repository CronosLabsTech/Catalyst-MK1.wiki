#!/usr/bin/env python3
"""Batch-optimize images for this wiki repo.

Primary goals:
- Reduce download size for GitHub/wiki pages.
- Keep visual quality high.
- Allow downsizing images to a max width.

Default behavior:
- Walks `images/` recursively.
- Converts JPG/PNG (and optionally GIF) to WebP.
- Resizes images wider than `--max-width` (default 1600px) with high-quality resampling.
- Writes alongside the original file as `name.webp`.
- Skips writing if the output is not smaller, unless `--keep-if-larger`.

Notes:
- The script does NOT rewrite Markdown links; it only generates optimized files.
- For PNGs with transparency, the script uses lossless WebP to preserve alpha.

Requires: Pillow (PIL)
"""

from __future__ import annotations

import argparse
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageSequence, ImageOps


SUPPORTED_INPUT_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tif", ".tiff"}


@dataclass(frozen=True)
class Stats:
    scanned: int = 0
    eligible: int = 0
    converted: int = 0
    skipped_existing: int = 0
    skipped_not_smaller: int = 0
    failed: int = 0
    bytes_in: int = 0
    bytes_out: int = 0


def iter_image_files(root: Path) -> Iterable[Path]:
    if root.is_file():
        if root.suffix.lower() in SUPPORTED_INPUT_EXTS:
            yield root
        return

    for path in root.rglob("*"):
        if path.is_file() and path.suffix.lower() in SUPPORTED_INPUT_EXTS:
            yield path


def compute_resize(size: tuple[int, int], max_width: int) -> tuple[int, int] | None:
    width, height = size
    if max_width <= 0:
        return None
    if width <= max_width:
        return None
    scale = max_width / float(width)
    new_w = max_width
    new_h = max(1, int(round(height * scale)))
    return new_w, new_h


def is_transparent(img: Image.Image) -> bool:
    if img.mode in ("RGBA", "LA"):
        return True
    if img.mode == "P":
        return "transparency" in img.info
    return False


def save_webp_still(
    img: Image.Image,
    out_path: Path,
    *,
    quality: int,
    lossless: bool,
    method: int,
) -> None:
    # Pillow will include EXIF only if explicitly passed via exif=...
    img.save(
        out_path,
        format="WEBP",
        quality=quality,
        method=method,
        lossless=lossless,
        exact=True,
    )


def save_webp_animated(
    frames: list[Image.Image],
    out_path: Path,
    *,
    duration_ms: int | list[int] | None,
    loop: int,
    quality: int,
    method: int,
) -> None:
    if not frames:
        raise ValueError("No frames")

    frames[0].save(
        out_path,
        format="WEBP",
        save_all=True,
        append_images=frames[1:],
        duration=duration_ms,
        loop=loop,
        quality=quality,
        method=method,
        minimize_size=True,
    )


def optimize_one(
    in_path: Path,
    *,
    max_width: int,
    quality: int,
    method: int,
    overwrite: bool,
    keep_if_larger: bool,
    convert_gif: bool,
    delete_original: bool,
    dry_run: bool,
) -> tuple[bool, str, int, int] | None:
    """Returns (converted?, message, bytes_in, bytes_out) or None if not eligible."""

    ext = in_path.suffix.lower()
    if ext not in SUPPORTED_INPUT_EXTS:
        return None
    if ext == ".gif" and not convert_gif:
        return None

    out_path = in_path.with_suffix(".webp")

    if out_path.exists() and not overwrite:
        return False, f"skip (exists): {out_path.relative_to(Path.cwd())}", in_path.stat().st_size, 0

    try:
        in_size = in_path.stat().st_size
    except FileNotFoundError:
        return False, f"skip (missing): {in_path}", 0, 0

    try:
        with Image.open(in_path) as im:
            if ext == ".gif":
                # Preserve animation frames
                duration = im.info.get("duration")
                loop = int(im.info.get("loop", 0))

                frames: list[Image.Image] = []
                for frame in ImageSequence.Iterator(im):
                    fr = frame.convert("RGBA")
                    new_size = compute_resize(fr.size, max_width)
                    if new_size is not None:
                        fr = fr.resize(new_size, Image.Resampling.LANCZOS)
                    frames.append(fr)

                if dry_run:
                    return True, f"would convert: {in_path.name} -> {out_path.name}", in_size, 0

                save_webp_animated(
                    frames,
                    out_path,
                    duration_ms=duration,
                    loop=loop,
                    quality=quality,
                    method=method,
                )
            else:
                # Still image
                # Apply EXIF orientation (common for phone/camera JPEGs) so output pixels
                # match the intended rotation even though we don't preserve EXIF.
                img = ImageOps.exif_transpose(im)
                if img.mode not in ("RGB", "RGBA"):
                    img = img.convert("RGBA" if is_transparent(img) else "RGB")

                new_size = compute_resize(img.size, max_width)
                if new_size is not None:
                    img = img.resize(new_size, Image.Resampling.LANCZOS)

                # Use lossless for transparency (keeps edges clean); otherwise use lossy.
                lossless = is_transparent(img) and ext == ".png"

                if dry_run:
                    return True, f"would convert: {in_path.name} -> {out_path.name}", in_size, 0

                save_webp_still(
                    img,
                    out_path,
                    quality=quality,
                    lossless=lossless,
                    method=method,
                )

        out_size = out_path.stat().st_size if out_path.exists() else 0

        if out_size and (out_size >= in_size) and not keep_if_larger:
            # Not a win; discard output
            if not dry_run and out_path.exists():
                out_path.unlink()
            return False, f"skip (not smaller): {in_path.name}", in_size, 0

        if delete_original and not dry_run:
            try:
                in_path.unlink()
            except OSError:
                # Don't treat as a full failure; output exists.
                pass

        return True, f"ok: {in_path.name} -> {out_path.name} ({in_size} -> {out_size} bytes)", in_size, out_size

    except Exception as e:  # noqa: BLE001
        # Best-effort; keep going.
        return False, f"fail: {in_path.name}: {e}", in_size, 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert images to efficient WebP files (optionally resize) for this repo.",
    )
    parser.add_argument(
        "--root",
        default="images",
        help="Input path (directory to scan recursively OR a single image file). Default: images",
    )
    parser.add_argument(
        "--max-width",
        type=int,
        default=1600,
        help="Resize images wider than this (pixels). Use 0 to disable resizing (default: 1600)",
    )
    parser.add_argument(
        "--quality",
        type=int,
        default=85,
        help="WebP quality (0-100). Higher = better quality/larger file (default: 85)",
    )
    parser.add_argument(
        "--method",
        type=int,
        default=6,
        help="WebP encoder effort (0-6). Higher = smaller/slower (default: 6)",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing .webp outputs",
    )
    parser.add_argument(
        "--keep-if-larger",
        action="store_true",
        help="Keep output even if it isn't smaller than the original",
    )
    parser.add_argument(
        "--convert-gif",
        action="store_true",
        help="Also convert GIFs to animated WebP",
    )
    parser.add_argument(
        "--delete-original",
        action="store_true",
        help="Delete original image after successful conversion (dangerous)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print what would happen without writing files",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    os.chdir(repo_root)

    input_path = Path(args.root).expanduser()
    if not input_path.is_absolute():
        input_path = (repo_root / input_path).resolve()
    else:
        input_path = input_path.resolve()

    if not input_path.exists():
        print(f"Input path not found: {input_path}")
        return 2
    if input_path.is_file() and input_path.suffix.lower() not in SUPPORTED_INPUT_EXTS:
        print(f"Unsupported file type: {input_path}")
        return 2

    # Normalize quality/method
    quality = max(0, min(100, int(args.quality)))
    method = max(0, min(6, int(args.method)))

    stats = Stats()

    for in_path in iter_image_files(input_path):
        stats = Stats(
            scanned=stats.scanned + 1,
            eligible=stats.eligible,
            converted=stats.converted,
            skipped_existing=stats.skipped_existing,
            skipped_not_smaller=stats.skipped_not_smaller,
            failed=stats.failed,
            bytes_in=stats.bytes_in,
            bytes_out=stats.bytes_out,
        )

        res = optimize_one(
            in_path,
            max_width=args.max_width,
            quality=quality,
            method=method,
            overwrite=args.overwrite,
            keep_if_larger=args.keep_if_larger,
            convert_gif=args.convert_gif,
            delete_original=args.delete_original,
            dry_run=args.dry_run,
        )
        if res is None:
            continue

        converted, msg, bin_size, bout_size = res
        stats = Stats(
            scanned=stats.scanned,
            eligible=stats.eligible + 1,
            converted=stats.converted + (1 if converted else 0),
            skipped_existing=stats.skipped_existing + (1 if msg.startswith("skip (exists)") else 0),
            skipped_not_smaller=stats.skipped_not_smaller + (1 if msg.startswith("skip (not smaller)") else 0),
            failed=stats.failed + (1 if msg.startswith("fail:") else 0),
            bytes_in=stats.bytes_in + (bin_size or 0),
            bytes_out=stats.bytes_out + (bout_size or 0),
        )
        print(msg)

    saved = stats.bytes_in - stats.bytes_out
    saved_pct = (saved / stats.bytes_in * 100.0) if stats.bytes_in else 0.0

    print("\nSummary")
    print("-------")
    print(f"Scanned:          {stats.scanned}")
    print(f"Eligible:         {stats.eligible}")
    print(f"Converted:        {stats.converted}")
    print(f"Skipped (exists): {stats.skipped_existing}")
    print(f"Skipped (size):   {stats.skipped_not_smaller}")
    print(f"Failed:           {stats.failed}")
    if stats.bytes_in:
        print(f"Bytes in:         {stats.bytes_in}")
    if stats.bytes_out:
        print(f"Bytes out:        {stats.bytes_out}")
    if stats.bytes_in and stats.bytes_out:
        print(f"Saved:            {saved} ({saved_pct:.1f}%)")

    return 0 if stats.failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
