# P3 LOAD-02 — Medium workload

## Fixed workload
- 50 test-subject mesh objects (ground, camera, lights counted separately).
- 10 seconds, 24 FPS, 240 frames per orientation.
- Landscape 1280×720; portrait 720×1280. Portrait orthographic scale is 30 to keep the full 10×5 object layout within the vertical composition.
- Eight parallel matrix jobs: four 60-frame chunks per orientation.
- Each render job timeout: 150 minutes. Rendering is stopped internally at 140 minutes to reserve nominal upload time.

## Workflow and failure handling
Manual workflow_dispatch only. Matrix strategy sets fail-fast: false and max-parallel: 8. Each chunk has a unique artifact name. Frames are written immediately; the JSONL frame journal is flushed per frame; chunk metrics are atomically updated after every completed frame. Resource metrics are periodically written by the monitor. Every render artifact upload uses if: always().

Validation also uses if: always(), downloads every available LOAD-02 artifact, and checks prepare/render job outcomes. It requires exactly frame numbers 0001–0240 once each per orientation, valid PNGs with correct dimensions, four complete 60-frame chunks per orientation, and valid metrics. Any failed/skipped job, missing artifact/frame, duplicate frame, incomplete chunk, or invalid metric makes validation fail. The final evidence artifact is uploaded even if validation fails.

## Time measurements
Workflow wall time is measured from the UTC timestamp recorded at the beginning of the prepare job until validation. The timestamp is exposed as a prepare job output and passed to the validation job. Total render time is the sum of the measured render_seconds values from the eight chunk metrics; partial metrics are included where available. Queue/setup/upload time is excluded from the render sum.

## Evidence and limits
Runner specs, Blender version, install/render logs, per-frame times, resource sampling, partial frames, chunk metrics and final validation report are retained for seven days. On SIGINT/SIGTERM, the process monitor forwards the signal to the Blender process group and allows up to 30 seconds for graceful shutdown before sending SIGKILL to the whole process group. Internal timeout reserves ten minutes for upload, but abrupt runner loss or forced cancellation can still prevent artifact upload. Eight jobs may queue due to account concurrency limits. Preparing this workflow does not run it.
