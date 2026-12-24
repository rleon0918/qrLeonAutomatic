# P3 LOAD-01 — Lightweight baseline

## Scope
One manually started baseline render using a Blender scene with exactly 10 test-subject mesh objects (ground, camera, and lights are counted separately). It renders 48 frames at 24 FPS in two configurations:
- Landscape: 800×450, 16:9
- Portrait: 450×800, 9:16

The same saved scene and assets are used for both runs; only camera framing and output dimensions change. This measures render duration, per-frame time, process-tree CPU and RSS memory, and PNG output integrity. It does not test audio, video encoding, asset reuse across scenes, long-form production, GPU rendering, or production-scale capacity.

## Run once from Android / GitHub
1. Open the repository in GitHub and tap Actions.
2. Choose “P3 LOAD-01 — Lightweight baseline”.
3. Tap “Run workflow”; keep branch main.
4. Tap the green “Run workflow” button once only.
5. Wait for completion, open the run, and download artifact qrleon-load-01-results.

The workflow trigger is workflow_dispatch only. There is no push, pull_request, schedule, or automatic trigger. It uses ubuntu-latest, a standard GitHub-hosted runner.

## Evidence collected
- Runner OS, architecture, logical CPU count, CPU model, RAM, disk, Python, and Blender version.
- Blender engine, dimensions, aspect ratio, FPS, frame count, PNG format and EEVEE sample setting if exposed by that Blender version.
- Installation, scene creation, render, validation, upload, and end-to-end elapsed times.
- Per-frame render times, average frame time, average and peak process-tree RSS, average process-tree CPU.
- 48 PNG files per orientation, dimensions, PNG signature/IHDR checks, and total bytes.
- JSON metrics, validation report, and logs.

CPU/RAM sampling polls every 0.25 seconds and covers Blender plus sampled child processes, not unrelated runner processes. Short peaks between samples can be missed. CPU percentage is normalized to all logical CPUs (100% means full runner CPU capacity). Upload duration and total elapsed time are reported in the Actions run summary/timeline because they are known only after upload completes.

## Artifact
Contains landscape/ and portrait/ PNG sequences, metrics.json, scene_metadata.json, validation_report.json, resource and render metrics JSON, runner_specs.txt, Blender version, and logs/. Retention is 7 days.

This workflow does not modify or invoke P2.1–P2.6 and does not run LOAD-02, LOAD-03, or P3.4.
