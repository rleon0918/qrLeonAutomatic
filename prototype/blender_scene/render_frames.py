#!/usr/bin/env python3
"""Render and validate the 48 frames of the P2.2 Blender scene."""

import argparse
import json
import struct
import sys
from pathlib import Path

import bpy


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="build/p2-3/frames")
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    return parser.parse_args(argv)


def validate_scene(scene):
    expected = {"Ground", "Animated_Sphere", "Scene_Camera", "Key_Light", "Fill_Light"}
    actual = set(scene.objects.keys())
    missing = expected - actual
    if missing:
        raise RuntimeError(f"P2.2 scene is missing objects: {sorted(missing)}")
    if scene.camera is None:
        raise RuntimeError("P2.2 scene has no active camera")
    if scene.frame_start != 1 or scene.frame_end != 48:
        raise RuntimeError(f"Unexpected frame range: {scene.frame_start}-{scene.frame_end}")
    if scene.render.resolution_x != 800 or scene.render.resolution_y != 450:
        raise RuntimeError("P2.2 scene resolution is not 800x450")
    subject = bpy.data.objects["Animated_Sphere"]
    if subject.animation_data is None or subject.animation_data.action is None:
        raise RuntimeError("Animated_Sphere has no animation action")


def png_dimensions(path):
    with path.open("rb") as stream:
        header = stream.read(24)
    if len(header) != 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise RuntimeError(f"Invalid or truncated PNG: {path}")
    if header[12:16] != b"IHDR":
        raise RuntimeError(f"PNG IHDR chunk missing: {path}")
    return struct.unpack(">II", header[16:24])


def main():
    args = parse_args()
    scene = bpy.context.scene
    validate_scene(scene)

    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.use_file_extension = True

    print("P2_3_BLENDER_VERSION=" + bpy.app.version_string)
    print("P2_3_SCENE_VALIDATION=PASS")
    print("P2_3_RENDER_ENGINE=" + scene.render.engine)

    for frame in range(1, 49):
        scene.frame_set(frame)
        scene.render.filepath = str(output_dir / f"frame_{frame:04d}.png")
        result = bpy.ops.render.render(write_still=True)
        if "FINISHED" not in result:
            raise RuntimeError(f"Blender did not finish rendering frame {frame}")
        path = output_dir / f"frame_{frame:04d}.png"
        if not path.is_file() or path.stat().st_size == 0:
            raise RuntimeError(f"Rendered frame missing or empty: {path}")
        width, height = png_dimensions(path)
        if (width, height) != (800, 450):
            raise RuntimeError(f"Wrong dimensions for {path.name}: {width}x{height}")
        print(f"P2_3_FRAME_OK={frame:04d} bytes={path.stat().st_size}")

    frames = sorted(output_dir.glob("frame_*.png"))
    expected_names = [f"frame_{frame:04d}.png" for frame in range(1, 49)]
    actual_names = [path.name for path in frames]
    if actual_names != expected_names:
        raise RuntimeError(f"Expected 48 sequential PNGs; found {len(frames)}")

    manifest = {
        "stage": "P2.3",
        "status": "rendered_and_validated",
        "blender_version": bpy.app.version_string,
        "render_engine": scene.render.engine,
        "frame_range": [1, 48],
        "frame_count": len(frames),
        "format": "PNG",
        "resolution": [800, 450],
        "frames": [
            {"file": path.name, "bytes": path.stat().st_size, "resolution": list(png_dimensions(path))}
            for path in frames
        ],
    }
    manifest_path = output_dir.parent / "render_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("P2_3_FRAME_COUNT=48")
    print("P2_3_RENDER_VALIDATION=PASS")
    print("P2_3_MANIFEST=" + str(manifest_path))


if __name__ == "__main__":
    main()
