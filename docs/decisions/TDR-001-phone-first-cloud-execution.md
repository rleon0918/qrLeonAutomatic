# Technical Decision Record: Phone-First Cloud Execution

**ID:** TDR-001  
**Status:** Accepted as a provisional project constraint  
**Date:** 2026-12-24  
**Stage:** B — technology evaluation

## Context

The project owner manages qrLeonAutomatic using an Android phone and GitHub. No desktop computer is available for local development or rendering. The platform vision is AI-Assisted Programmatic Animation: code and a controllable animation/rendering engine produce the visuals; AI assists planning, scripts, storyboards, orchestration, and optional voice-over.

The first technical plan must therefore not require local desktop software on the owner's phone.

## Decision

1. Treat the phone as the control and review device, not as the required rendering machine.
2. Keep source code, documentation, workflow definitions, and small test fixtures in GitHub.
3. Execute validation, scripts, and initial prototypes on GitHub-hosted runners or another cloud environment connected to the repository.
4. Start with a manually triggered, low-risk GitHub Actions smoke test before any renderer or external paid service is introduced.
5. Keep renderer and asset storage replaceable. GitHub Actions is an initial execution candidate, not a confirmed production renderer.
6. Defer the 2D/3D scope decision until a small cloud prototype provides useful evidence.
7. Do not require generative image/video services for the visual production path. AI language and voice services remain optional integrations.

## Consequences

### Benefits
- The owner can manage the project from a phone.
- No desktop installation is required for the initial repository workflow.
- Cloud execution can be inspected through GitHub Actions logs and artifacts.
- The architecture remains open while the 2D/3D decision is deferred.

### Limitations and risks
- GitHub Actions runner limits may prevent complex or long renders.
- Large media outputs need appropriate artifact/object storage rather than Git history.
- External cloud execution may require accounts, configuration, and payment.
- A successful smoke test proves only that a cloud job runs and returns a small artifact; it does not prove animation rendering capability.

## Revisit when

Revisit this decision after P0/P1 prototype evidence, or if the project owner gains access to a desktop environment or selects a dedicated rendering service.
