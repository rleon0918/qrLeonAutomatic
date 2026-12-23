#!/usr/bin/env python3
"""Generate deterministic SVG and PNG frames using only Python's standard library."""
from __future__ import annotations
import argparse, json, math, struct, zlib
from pathlib import Path

WIDTH, HEIGHT, DEFAULT_FRAMES = 800, 450, 60
SVG_NS = "http://www.w3.org/2000/svg"
BACKGROUND, BALL = (24, 36, 58), (85, 200, 255)

def frame_position(index: int, count: int) -> float:
    return 50 + index / max(count - 1, 1) * 700

def frame_svg(index: int, count: int) -> str:
    x = frame_position(index, count)
    return f'''<svg xmlns="{SVG_NS}" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Animation frame">
 <rect width="100%" height="100%" fill="#18243a"/>
 <circle cx="{x:.2f}" cy="225" r="35" fill="#55c8ff"/>
 <text x="400" y="55" fill="#ffffff" text-anchor="middle" font-family="sans-serif" font-size="24">Programmatic Animation</text>
 <text x="400" y="410" fill="#c6d4e8" text-anchor="middle" font-family="sans-serif" font-size="16">Frame {index + 1} / {count}</text>
</svg>
'''

def animated_svg() -> str:
    return f'''<svg xmlns="{SVG_NS}" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="A blue ball moving from left to right">
 <title>qrLeonAutomatic - Programmatic Scene Prototype</title>
 <rect width="100%" height="100%" fill="#18243a"/>
 <text x="400" y="55" fill="#ffffff" text-anchor="middle" font-family="sans-serif" font-size="24">Programmatic Animation</text>
 <circle cx="50" cy="225" r="35" fill="#55c8ff"><animate attributeName="cx" values="50;750" dur="3s" repeatCount="indefinite"/></circle>
 <text x="400" y="410" fill="#c6d4e8" text-anchor="middle" font-family="sans-serif" font-size="16">Generated with Python and SVG</text>
</svg>
'''

def _chunk(kind: bytes, data: bytes) -> bytes:
    payload = kind + data
    return struct.pack(">I", len(data)) + payload + struct.pack(">I", zlib.crc32(payload) & 0xffffffff)

def frame_png(index: int, count: int) -> bytes:
    """Create a standards-compliant RGB PNG without third-party packages."""
    cx, cy, radius = frame_position(index, count), HEIGHT / 2, 35
    rows = []
    for y in range(HEIGHT):
        row = bytearray([0])
        for x in range(WIDTH):
            row.extend(BALL if (x-cx)**2 + (y-cy)**2 <= radius**2 else BACKGROUND)
        rows.append(row)
    header = struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", header)
            + _chunk(b"IDAT", zlib.compress(b"".join(rows), 9))
            + _chunk(b"IEND", b""))

def generate(output_dir: Path, frame_count: int = DEFAULT_FRAMES) -> dict:
    if frame_count < 2:
        raise ValueError("frame_count must be at least 2")
    frames = output_dir / "frames"
    frames.mkdir(parents=True, exist_ok=True)
    (output_dir / "scene.svg").write_text(animated_svg(), encoding="utf-8")
    for index in range(frame_count):
        stem = f"frame_{index:03}"
        (frames / f"{stem}.svg").write_text(frame_svg(index, frame_count), encoding="utf-8")
        (frames / f"{stem}.png").write_bytes(frame_png(index, frame_count))
    manifest = {
        "project": "qrLeonAutomatic", "prototype": "P1 - Programmatic Scene Output",
        "format": ["SVG", "PNG"], "width": WIDTH, "height": HEIGHT,
        "frame_count": frame_count, "animation": "blue circle moves from x=50 to x=750",
        "main_output": "scene.svg", "frames_directory": "frames/",
        "frame_formats": ["SVG", "PNG"], "dependencies": "Python standard library only"
    }
    (output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("prototype-output/programmatic-scene"))
    parser.add_argument("--frames", type=int, default=DEFAULT_FRAMES)
    args = parser.parse_args()
    manifest = generate(args.output_dir, args.frames)
    print(f"Generated: {args.output_dir / manifest['main_output']}")
    print(f"Frames: {manifest['frame_count']} SVG + PNG pairs")
    print(f"Manifest: {args.output_dir / 'manifest.json'}")

if __name__ == "__main__":
    main()
