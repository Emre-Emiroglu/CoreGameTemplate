---
name: launch
description: Launch workflow of the GameStudioKit studio — the release-manager runs the release checklist (versions, release build, signing references, store compliance, store listings, staged rollout and rollback), the qa-lead confirms sign-off, the publishing-lead writes the launch plan and the first weeks of live ops, and the Head of Studio submits and approves each rollout step. Use when the soft-launch gate has passed, to prepare a store release or update, or to plan a staged rollout.
argument-hint: "[version]"
---

# /launch

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Submissions,
signing secrets, store consoles and rollout buttons belong to the Head of Studio.

1. **Readiness**: soft-launch gate approved (or the Head of Studio's explicit decision for a direct
   launch); a QA pass with SIGN-OFF for the release build (`/qa-pass`).
2. **Plan (parallel)**:
   - `release-manager`: `Studio/Publishing/release/checklist-<version>.md` (template `release-checklist.md`),
     final `store-listing.md`; build steps with the Unity CLI when available (report exactly what ran).
   - `publishing-lead`: `Studio/Publishing/launch.md` (template `publishing-phase.md`) and `liveops.md`
     for the first weeks (template `liveops.md`).
3. **Review with the Head of Studio**: walk through the open checklist items (each one theirs or an
   agent's), store compliance items to check in the consoles, the rollout steps and halt thresholds.
4. **Rollout**: the Head of Studio submits and moves each step; after each, they share crash/ANR/KPI
   numbers and the release-manager recommends continue / halt / rollback.
5. Record decisions in the checklist and `active.md`; next step `/gate-check launch`, then `/liveops`.
