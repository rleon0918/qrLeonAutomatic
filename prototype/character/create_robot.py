#!/usr/bin/env python3
"""Build a simple rigged robot character and animate a walk-and-wave prototype.

Run:
  blender --background --factory-startup --python prototype/character/create_robot.py -- --output-dir build/character
"""

import argparse
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="build/character")
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    return parser.parse_args(argv)


def material(name, color, metallic=0.0, roughness=0.45):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


def make_cube(name, location, scale, mat, bevel=0.08):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new("Soft_Edges", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        obj.modifiers.new("Weighted_Normals", "WEIGHTED_NORMAL")
    return obj


def point_at(obj, target):
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def create_rig():
    arm_data = bpy.data.armatures.new("Explorer_Robot_Rig")
    arm = bpy.data.objects.new("Explorer_Robot_Rig", arm_data)
    bpy.context.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")

    bones = {
        "root": ((0, 0, 0.10), (0, 0, 0.55), None),
        "torso": ((0, 0, 1.00), (0, 0, 2.05), "root"),
        "head": ((0, 0, 2.05), (0, 0, 2.65), "torso"),
        "upper_arm.L": ((-0.48, 0, 1.88), (-0.82, 0, 1.35), "torso"),
        "forearm.L": ((-0.82, 0, 1.35), (-0.86, 0, 0.95), "upper_arm.L"),
        "upper_arm.R": ((0.48, 0, 1.88), (0.82, 0, 1.35), "torso"),
        "forearm.R": ((0.82, 0, 1.35), (0.86, 0, 0.95), "upper_arm.R"),
        "thigh.L": ((-0.25, 0, 1.00), (-0.28, 0, 0.55), "root"),
        "shin.L": ((-0.28, 0, 0.55), (-0.28, 0, 0.12), "thigh.L"),
        "thigh.R": ((0.25, 0, 1.00), (0.28, 0, 0.55), "root"),
        "shin.R": ((0.28, 0, 0.55), (0.28, 0, 0.12), "thigh.R"),
    }
    edit_bones = {}
    for name, (head, tail, parent) in bones.items():
        bone = arm_data.edit_bones.new(name)
        bone.head = head
        bone.tail = tail
        edit_bones[name] = bone
    for name, (_, _, parent) in bones.items():
        if parent:
            edit_bones[name].parent = edit_bones[parent]
            edit_bones[name].use_connect = False
    bpy.ops.object.mode_set(mode="OBJECT")
    arm.show_in_front = True
    return arm


def bind_to_bone(obj, arm, bone_name):
    group = obj.vertex_groups.new(name=bone_name)
    group.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
    modifier = obj.modifiers.new("Robot_Armature", "ARMATURE")
    modifier.object = arm
    obj.parent = arm


def animate(arm):
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = 48
    scene.render.fps = 24
    pose = arm.pose.bones

    def key(bone_name, frame, rotation):
        bone = pose[bone_name]
        bone.rotation_mode = "XYZ"
        bone.rotation_euler = rotation
        bone.keyframe_insert(data_path="rotation_euler", frame=frame, group=bone_name)

    # Smooth 48-frame walk cycle. The final frame returns to the first pose.
    for frame, angle in ((1, -0.35), (13, 0.35), (25, -0.35), (37, 0.35), (48, -0.35)):
        key("thigh.L", frame, (angle, 0, 0))
        key("thigh.R", frame, (-angle, 0, 0))
        key("upper_arm.L", frame, (-angle * 0.7, 0, 0))
        key("upper_arm.R", frame, (angle * 0.7, 0, 0))
    # The right forearm waves independently; it no longer overwrites the
    # shoulder swing used by the walk cycle.
    for frame, angle in ((1, -0.25), (7, 0.35), (13, -0.25), (19, 0.35),
                         (25, -0.25), (31, 0.35), (37, -0.25), (43, 0.35),
                         (48, -0.25)):
        key("forearm.R", frame, (0.0, 0.0, angle))

    # Blender's default keyframe interpolation is Bezier. Avoid direct
    # Action.fcurves access because Blender 5 uses layered/slotted Actions.
    scene.frame_set(1)


def build_scene(output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    engine_items = scene.render.bl_rna.properties["engine"].enum_items
    engines = {item.identifier for item in engine_items}
    scene.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in engines else "BLENDER_EEVEE_NEXT"
    scene.render.resolution_x = 800
    scene.render.resolution_y = 450
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.frame_start = 1
    scene.frame_end = 48

    blue = material("Robot_Blue_Enamel", (0.08, 0.32, 0.72), 0.45)
    dark = material("Robot_Dark_Joints", (0.035, 0.055, 0.08), 0.25)
    gold = material("Robot_Gold_Details", (0.95, 0.55, 0.08), 0.35)
    glass = material("Robot_Visor", (0.03, 0.65, 0.78), 0.6, 0.2)

    arm = create_rig()
    parts = [
        ("Torso", (0, 0, 1.52), (0.92, 0.48, 1.02), blue, "torso"),
        ("Chest_Panel", (0, -0.255, 1.58), (0.48, 0.035, 0.35), gold, "torso"),
        ("Head", (0, 0, 2.32), (0.68, 0.58, 0.58), blue, "head"),
        ("Visor", (0, -0.302, 2.34), (0.48, 0.035, 0.20), glass, "head"),
        ("Antenna", (0, 0, 2.72), (0.10, 0.10, 0.20), gold, "head"),
        ("Left_Upper_Arm", (-0.66, 0, 1.62), (0.28, 0.32, 0.62), blue, "upper_arm.L"),
        ("Left_Forearm", (-0.84, 0, 1.15), (0.26, 0.30, 0.46), gold, "forearm.L"),
        ("Right_Upper_Arm", (0.66, 0, 1.62), (0.28, 0.32, 0.62), blue, "upper_arm.R"),
        ("Right_Forearm", (0.84, 0, 1.15), (0.26, 0.30, 0.46), gold, "forearm.R"),
        ("Left_Thigh", (-0.25, 0, 0.78), (0.34, 0.38, 0.48), blue, "thigh.L"),
        ("Left_Shin", (-0.28, 0, 0.34), (0.30, 0.34, 0.42), dark, "shin.L"),
        ("Left_Foot", (-0.28, -0.12, 0.10), (0.42, 0.62, 0.18), gold, "shin.L"),
        ("Right_Thigh", (0.25, 0, 0.78), (0.34, 0.38, 0.48), blue, "thigh.R"),
        ("Right_Shin", (0.28, 0, 0.34), (0.30, 0.34, 0.42), dark, "shin.R"),
        ("Right_Foot", (0.28, -0.12, 0.10), (0.42, 0.62, 0.18), gold, "shin.R"),
    ]
    for name, location, scale, mat, bone in parts:
        obj = make_cube(name, location, scale, mat)
        bind_to_bone(obj, arm, bone)

    # Ground and presentation.
    floor_mat = material("Studio_Ground", (0.12, 0.15, 0.20))
    make_cube("Ground", (0, 0, -0.08), (12, 12, 0.12), floor_mat, 0.02)
    bpy.ops.object.camera_add(location=(4.6, -7.5, 3.4))
    camera = bpy.context.object
    camera.name = "Character_Camera"
    point_at(camera, (0, 0, 1.35))
    camera.data.lens = 52
    scene.camera = camera
    bpy.ops.object.light_add(type="AREA", location=(1, -4, 6))
    key_light = bpy.context.object
    key_light.name = "Key_Light"
    key_light.data.energy = 850
    key_light.data.shape = "DISK"
    key_light.data.size = 5
    point_at(key_light, (0, 0, 1.2))
    bpy.ops.object.light_add(type="AREA", location=(-4, 1, 3))
    fill_light = bpy.context.object
    fill_light.name = "Fill_Light"
    fill_light.data.energy = 400
    fill_light.data.size = 4
    point_at(fill_light, (0, 0, 1.2))

    animate(arm)
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = "//robot_preview"
    scene.frame_set(1)

    required_bones = {
        "root", "torso", "head", "upper_arm.L", "forearm.L",
        "upper_arm.R", "forearm.R", "thigh.L", "shin.L", "thigh.R", "shin.R"
    }
    actual_bones = set(arm.data.bones.keys())
    missing = required_bones - actual_bones
    if missing:
        raise RuntimeError("Missing rig bones: " + ", ".join(sorted(missing)))
    if not arm.animation_data or not arm.animation_data.action:
        raise RuntimeError("Robot animation action was not created")
    if scene.frame_end != 48:
        raise RuntimeError("Unexpected animation frame range")

    blend_path = output_dir / "qrleon_robot_character.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    metadata = {
        "stage": "CHARACTER-PROTOTYPE-01",
        "status": "scene_created_and_validated",
        "blender_version": bpy.app.version_string,
        "character": "simple_blue_explorer_robot",
        "rig_object": arm.name,
        "bone_count": len(arm.data.bones),
        "bones": sorted(arm.data.bones.keys()),
        "animation_action": arm.animation_data.action.name,
        "frame_range": [scene.frame_start, scene.frame_end],
        "fps": scene.render.fps,
        "resolution": [scene.render.resolution_x, scene.render.resolution_y],
        "blend_file": blend_path.name,
        "render_performed": False
    }
    (output_dir / "character_metadata.json").write_text(
        json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
    )
    print("CHARACTER_RIG_VALIDATION=PASS")
    print("CHARACTER_ANIMATION_VALIDATION=PASS")
    print("CHARACTER_BLEND_FILE=" + str(blend_path))


if __name__ == "__main__":
    build_scene(arguments().output_dir)
