# P2.2 — Programmatic Blender Scene

This prototype uses Blender's bundled Python API (`bpy`) to create a small 3D scene.

## Scene contents

- A smooth blue sphere with location and rotation keyframes.
- A ground plane with a simple matte material.
- A camera aimed at the scene.
- Area key and fill lights.
- A 48-frame timeline at 24 FPS, with an 800×450 output configuration.

## Run locally in Blender

```bash
blender --background --factory-startup --python prototype/blender_scene/create_scene.py -- --output-dir build/p2-2
```

The script saves `p2_2_programmatic_scene.blend` and `scene_metadata.json` in the output directory.

## Scope boundary

P2.2 creates and structurally validates a Blender scene file. It does **not** render frames, create an MP4, or prove production-scale rendering performance. Those checks belong to later prototype stages.
