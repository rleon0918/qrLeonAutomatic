#!/usr/bin/env python3
"""Generate a small, deterministic programmatic animation scene using SVG."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


WIDTH = 800
HEIGHT = 450
DEFAULT_FRAMES = 60
SVG_NS = "http://www.w3.org/2000/svg"


def frame_svg(frame_index: int, total_frames: int) -> str:
    """Return one static SVG frame with the ball at its calculated position."""
    progress = frame_index / max(total_frames - 1, 1)
    x = 50 + progress * 700
    return f'''<svg xmlns="{SVG_NS}" width="{WIDTH}" height="{HEIGHT}"
 viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Animation frame">
 <rect width="100%" height="100%" fill="#18243a"/>
 <circle cx="{x:.2f}" cy="225" r="35" fill="#55c8ff"/>
 <text x="400" y="55" fill="#ffffff" text-anchor="middle"
  font-family="sans-serif" font-size="24">Programmatic Animation</text>
 <text x="400" y="410" fill="#c6d4e8" text-anchor="middle"
  font-family="sans-serif" font-size="16">Frame {frame_index + 1} / {total_frames}</text>
</svg>
'''


def animated_svg() -> str:
    """Return a self-animating SVG that can be opened in a modern browser."""
    return f'''<svg xmlns="{SVG_NS}" width="{WIDTH}" height="{HEIGHT}"
 viewBox="0 0 {WIDTH} {HEIGHT}" role="img"
 aria-label="A blue ball moving from left to right">
 <title>qrLeonAutomatic - Programmatic Scene Prototype</title>
 <rect width="100%" height="100%" fill="#18243a"/>
 <text x="400" y="55" fill="#ffffff" text-anchor="middle"
  font-family="sans-serif" font-size="24">Programmatic Animation</text>
 <circle cx="50" cy="225" r="35" fill="#55c8ff">
  <animate attributeName="cx" values="50;750" dur="3s"
   repeatCount="indefinite"/>
 </circle>
 <text x="400" y="410" fill="#c6d4e8" text-anchor="middle"
  font-family="sans-serif" font-size="16">Generated with Python and SVG</text>
</svg>
'''


def generate(output_dir: Path, frame_count: int = DEFAULT_FRAMES) -> dict:
    """Write the animated scene, individual frames, and a manifest."""
    if frame_count < 2:
        raise ValueError("frame_count must be at least 2")

    frames_dir = output_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "scene.svg").write_text(animated_svg(), encoding="utf-8")

    for index in range(frame_count):
        (frames_dir / f"frame_{index:03}.svg").write_text(
            frame_svg(index, frame_count), encoding="utf-8"
        )

    manifest = {
        "project": "qrLeonAutomatic",
        "prototype": "P1 - Programmatic Scene Output",
        "format": "SVG",
        "width": WIDTH,
        "height": HEIGHT,
        "frame_count": frame_count,
        "animation": "blue circle moves from x=50 to x=750",
        "main_output": "scene.svg",
        "frames_directory": "frames/",
        "dependencies": "Python standard library only",
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("prototype-output/programmatic-scene"),
        help="Directory where scene files will be written",
    )
    parser.add_argument(
        "--frames", type=int, default=DEFAULT_FRAMES,
        help="Number of individual SVG frames to generate (minimum: 2)",
    )
    args = parser.parse_args()
    manifest = generate(args.output_dir, args.frames)
    print(f"Generated: {args.output_dir / manifest['main_output']}")
    print(f"Frames: {manifest['frame_count']}")
    print(f"Manifest: {args.output_dir / 'manifest.json'}")


if __name__ == "__main__":
    main()
