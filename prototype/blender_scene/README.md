# Blender P2.3 — Rendered Animation Frames

This stage renders the existing 48-frame P2.2 animated sphere scene to PNG images in GitHub Actions.

## Output

- `build/p2-3/frames/frame_0001.png` through `frame_0048.png`
- Resolution: 800 × 450 pixels
- Format: PNG
- `build/p2-3/render_manifest.json` records frame metadata and file sizes.

## Run locally

First create the P2.2 scene, then render the saved file:

```bash
blender --background --factory-startup --python prototype/blender_scene/create_scene.py -- --output-dir build/p2-3/input
blender --background build/p2-3/input/p2_2_programmatic_scene.blend --python prototype/blender_scene/render_frames.py -- --output-dir build/p2-3/frames
```

## Validation

The Blender script checks the expected P2.2 objects, active camera, animation action, frame range, resolution, and each rendered PNG. The workflow independently checks that exactly 48 sequential PNG files exist, each has a valid PNG signature and an 800 × 450 IHDR, and none is empty.

## Scope boundary

P2.3 does not modify scene design or keyframes. It does not create an MP4, combine frames into video, or add audio/voice-over. Those tasks are outside this stage and require separate approval.
