#!/usr/bin/env python3
"""Validate the robot rig and render every frame for a smooth preview."""

import json
import sys
from pathlib import Path

import bpy


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(args) != 1:
        raise SystemExit("Usage: blender --background FILE.blend --python validate_character.py -- OUTPUT_DIR")

    output_dir = Path(args[0]).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    arm = bpy.data.objects.get("Explorer_Robot_Rig")

    required_bones = {
        "root", "torso", "head", "upper_arm.L", "forearm.L",
        "upper_arm.R", "forearm.R", "thigh.L", "shin.L", "thigh.R", "shin.R",
    }
    if arm is None or arm.type != "ARMATURE":
        raise RuntimeError("Explorer_Robot_Rig armature is missing")

    actual_bones = set(arm.data.bones.keys())
    missing = sorted(required_bones - actual_bones)
    if missing:
        raise RuntimeError("Missing required bones: " + ", ".join(missing))

    action = arm.animation_data.action if arm.animation_data else None
    if action is None:
        raise RuntimeError("Armature animation action is missing")

    character_meshes = [
        obj for obj in scene.objects
        if obj.type == "MESH" and obj.name not in {"Ground"}
        and obj.name not in {"Camera", "Cube"}
    ]
    if len(character_meshes) < 10:
        raise RuntimeError("Too few character mesh parts were found")

    unbound = []
    for obj in character_meshes:
        has_modifier = any(
            modifier.type == "ARMATURE" and modifier.object == arm
            for modifier in obj.modifiers
        )
        if not has_modifier or not obj.vertex_groups:
            unbound.append(obj.name)
    if unbound:
        raise RuntimeError("Character meshes without armature binding: " + ", ".join(unbound))

    scene.frame_set(1)
    left_leg_frame_1 = arm.pose.bones["thigh.L"].rotation_euler.x
    scene.frame_set(13)
    left_leg_frame_13 = arm.pose.bones["thigh.L"].rotation_euler.x
    if abs(left_leg_frame_1 - left_leg_frame_13) < 0.1:
        raise RuntimeError("Walk-cycle leg does not change between test frames")

    scene.frame_set(1)
    wave_frame_1 = arm.pose.bones["forearm.R"].rotation_euler.z
    scene.frame_set(7)
    wave_frame_7 = arm.pose.bones["forearm.R"].rotation_euler.z
    if abs(wave_frame_1 - wave_frame_7) < 0.1:
        raise RuntimeError("Right forearm wave does not change between test frames")

    rendered = []
    scene.render.image_settings.file_format = "PNG"
    scene.render.resolution_percentage = 100
    for frame in range(scene.frame_start, scene.frame_end + 1):
        scene.frame_set(frame)
        target = output_dir / ("robot_frame_%02d.png" % frame)
        scene.render.filepath = str(target)
        bpy.ops.render.render(write_still=True)
        if not target.is_file() or target.stat().st_size < 1000:
            raise RuntimeError("Render output missing or unexpectedly small: " + str(target))
        rendered.append({"frame": frame, "file": target.name, "bytes": target.stat().st_size})

    report = {
        "stage": "CHARACTER-PROTOTYPE-01",
        "status": "PASS",
        "blender_version": bpy.app.version_string,
        "armature": arm.name,
        "bone_count": len(actual_bones),
        "animation_action": action.name,
        "frame_range": [scene.frame_start, scene.frame_end],
        "character_mesh_count": len(character_meshes),
        "walk_cycle_change_detected": True,
        "rendered_frames": rendered,
    }
    report["right_forearm_wave_change_detected"] = True
    report["rendered_frame_count"] = len(rendered)
    metadata_path = output_dir / "character_metadata.json"
    if metadata_path.is_file():
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        metadata["render_performed"] = True
        metadata["rendered_frame_count"] = len(rendered)
        metadata["rendered_frames"] = [item["file"] for item in rendered]
        metadata_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")

    report_path = output_dir / "character_test_report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("CHARACTER_RIG_TEST=PASS")
    print("CHARACTER_ANIMATION_TEST=PASS")
    print("CHARACTER_RENDER_TEST=PASS")
    print("CHARACTER_REPORT=" + str(report_path))


if __name__ == "__main__":
    main()
