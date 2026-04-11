<!-- START doctoc generated TOC please keep comment here to allow auto update -->
<!-- DON'T EDIT THIS SECTION, INSTEAD RE-RUN doctoc TO UPDATE -->
**Table of Contents**  *generated with [DocToc](https://github.com/thlorenz/doctoc)*

- [Image Optimization Utility](#image-optimization-utility)
  - [Install](#install)
  - [Optimize still images (recommended first pass)](#optimize-still-images-recommended-first-pass)
  - [Optimize a single file](#optimize-a-single-file)
  - [Include GIF animations (optional)](#include-gif-animations-optional)
  - [Dry run](#dry-run)
  - [Destructive options](#destructive-options)

<!-- END doctoc generated TOC please keep comment here to allow auto update -->

# Image Optimization Utility

This repo is image-heavy; these utilities help reduce page load times by generating smaller, modern image formats.

## Install

From the repo root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r util/requirements.txt
```

## Optimize still images (recommended first pass)

Converts `.jpg/.png` to `.webp` and downsizes anything wider than `--max-width`.

```bash
python util/optimize_images.py --root images --max-width 1600 --quality 85
```

## Optimize a single file

```bash
python util/optimize_images.py --root images/overview-mk1-light.png --max-width 1600 --quality 85
```

Notes:
- The script writes `name.webp` next to the original and keeps the original by default.
- It skips outputs that aren't smaller than the original unless you pass `--keep-if-larger`.

## Include GIF animations (optional)

This converts `.gif` to **animated WebP** (often smaller than GIF, but verify GitHub rendering meets your needs).

```bash
python util/optimize_images.py --root images --max-width 1600 --quality 80 --convert-gif
```

## Dry run

```bash
python util/optimize_images.py --root images --dry-run
```

## Destructive options

If you want to remove originals after you verify the `.webp` outputs look good:

```bash
python util/optimize_images.py --root images --delete-original
```

Be careful: deleting originals will also require updating Markdown references if they point at the original extensions.
