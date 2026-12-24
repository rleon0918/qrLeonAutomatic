#!/usr/bin/env python3
"""Create and validate a minimal animated Blender scene without rendering."""

import argparse
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def parse_output_dir():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="build/p2-2", help="Directory for the .blend file and metadata")
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    args = parser.parse_args(argv)
    return Path(args.output_dir).resolve()


def point_camera(camera, target):
    direction = Vector(target) - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def create_scene(output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)

    scene = bpy.context.scene
    if scene.world is None:
        scene.world = bpy.data.worlds.new("Scene_World")
    # Blender 5.0.1 on the GitHub runner exposes BLENDER_EEVEE (not
    # BLENDER_EEVEE_NEXT). Check the RNA enum before assigning it so an
    # incompatible Blender build fails with a clear diagnostic.
    engine_items = scene.render.bl_rna.properties["engine"].enum_items
    available_engines = {item.identifier for item in engine_items}
    required_engine = "BLENDER_EEVEE"
    if required_engine not in available_engines:
        raise RuntimeError(
            f"Required render engine {required_engine!r} is unavailable; "
            f"available engines: {sorted(available_engines)}"
        )
    scene.render.engine = required_engine
    print("P2_2_BLENDER_VERSION=" + bpy.app.version_string)
    print("P2_2_RENDER_ENGINE=" + scene.render.engine)
    scene.render.resolution_x = 800
    scene.render.resolution_y = 450
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.frame_start = 1
    scene.frame_end = 48
    scene.world.color = (0.08, 0.08, 0.08)

    # Ground plane.
    bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))
    floor = bpy.context.object
    floor.name = "Ground"

    floor_material = bpy.data.materials.new("Ground_Matte")
    floor_material.diffuse_color = (0.18, 0.22, 0.28, 1)
    floor_material.use_nodes = True
    floor_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.18, 0.22, 0.28, 1)
    floor.data.materials.append(floor_material)

    # Animated subject.
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.8, location=(-2, 0, 0.8))
    subject = bpy.context.object
    subject.name = "Animated_Sphere"
    bpy.ops.object.shade_smooth()

    subject_material = bpy.data.materials.new("Subject_Blue")
    subject_material.diffuse_color = (0.08, 0.35, 0.85, 1)
    subject_material.use_nodes = True
    subject_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.08, 0.35, 0.85, 1)
    subject.data.materials.append(subject_material)

    subject.location = (-2, 0, 0.8)
    assert subject.keyframe_insert(data_path="location", frame=1)
    subject.rotation_euler[2] = 0
    assert subject.keyframe_insert(data_path="rotation_euler", frame=1)

    subject.location = (2, 0, 0.8)
    subject.rotation_euler[2] = 6.283185307179586
    assert subject.keyframe_insert(data_path="location", frame=48)
    assert subject.keyframe_insert(data_path="rotation_euler", frame=48)

    # Camera.
    bpy.ops.object.camera_add(location=(7, -10, 7))
    camera = bpy.context.object
    camera.name = "Scene_Camera"
    point_camera(camera, (0, 0, 0.5))
    camera.data.lens = 50
    scene.camera = camera

    # Two lights provide a simple readable setup.
    bpy.ops.object.light_add(type="AREA", location=(1, -4, 7))
    key_light = bpy.context.object
    key_light.name = "Key_Light"
    key_light.data.energy = 900
    key_light.data.shape = "DISK"
    key_light.data.size = 5
    point_camera(key_light, (0, 0, 0))

    bpy.ops.object.light_add(type="AREA", location=(-4, 2, 4))
    fill_light = bpy.context.object
    fill_light.name = "Fill_Light"
    fill_light.data.energy = 350
    fill_light.data.size = 4
    point_camera(fill_light, (0, 0, 0.5))

    scene.frame_set(1)
    scene.render.filepath = "//p2_2_not_rendered"
    scene.render.image_settings.file_format = "PNG"

    # Assertions are deliberately structural: this stage creates a scene, not rendered frames.
    assert scene.camera is not None
    assert floor.type == "MESH"
    assert subject.type == "MESH"
    assert subject.animation_data is not None
    assert subject.animation_data.action is not None
    # Check that keyframes evaluate to the intended endpoints, not merely
    # that an Action datablock exists (Blender 5 uses slotted Actions).
    scene.frame_set(1)
    assert abs(subject.location.x - (-2.0)) < 1e-4, subject.location.x
    scene.frame_set(48)
    assert abs(subject.location.x - 2.0) < 1e-4, subject.location.x
    scene.frame_set(1)
    assert len(scene.objects) >= 6
    assert scene.frame_start == 1 and scene.frame_end == 48
    assert scene.render.resolution_x == 800 and scene.render.resolution_y == 450

    blend_path = output_dir / "p2_2_programmatic_scene.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))

    metadata = {
        "stage": "P2.2",
        "status": "scene_created_and_saved",
        "blender_version": bpy.app.version_string,
        "scene_objects": sorted(obj.name for obj in scene.objects),
        "camera": scene.camera.name,
        "animated_object": subject.name,
        "frame_range": [scene.frame_start, scene.frame_end],
        "fps": scene.render.fps,
        "resolution": [scene.render.resolution_x, scene.render.resolution_y],
        "blend_file": blend_path.name,
        "render_performed": False,
    }
    (output_dir / "scene_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print("P2_2_KEYFRAME_ENDPOINTS=PASS")
    print("P2_2_SCENE_VALIDATION=PASS")
    print("P2_2_BLEND_FILE=" + str(blend_path))
    print("P2_2_RENDER_PERFORMED=False")


if __name__ == "__main__":
    create_scene(parse_output_dir())
