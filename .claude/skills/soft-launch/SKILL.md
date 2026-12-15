---
name: soft-launch
description: Soft-launch workflow of the GameStudioKit studio — readiness (QA sign-off, analytics verified, SDKs behind interfaces, consent, release checklist), the soft-launch plan (markets, duration, KPI targets, traffic) by the publishing-lead with the analytics-engineer, monetization-designer and release-manager, then KPI reports and iterate/launch/stop recommendations in Studio/Publishing/soft-launch.md. Use when the prototype gate has passed, to prepare or run a soft launch, or to analyse soft-launch KPIs.
argument-hint: "[plan | report]"
---

# /soft-launch

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Store accounts,
submissions, payments and SDK accounts are the Head of Studio's.

## Plan

1. Prototype gate approved (`Studio/Production/gates/`); otherwise recommend `/gate-check prototype`.
2. Ask the Head of Studio what is still open in the profile's `publishing` block (publisher, stores, SDK
   choices per role: analytics, ads, IAP, remote config, crash reporting) — one AskUserQuestion round.
3. Delegate **in parallel** under `publishing-lead`:
   - `publishing-lead`: `Studio/Publishing/soft-launch.md` (template `publishing-phase.md`), `kpis.md` targets.
   - `analytics-engineer`: `Studio/Publishing/analytics.md` — taxonomy complete for the targets; the code
     tasks needed (interfaces, adapters, consent) returned as backlog task proposals.
   - `monetization-designer`: `Studio/Publishing/monetization.md` and its tasks.
   - `release-manager`: `Studio/Publishing/release/checklist-<version>.md` and `store-listing.md` drafts.
4. Show the plan and the proposed tasks; on approval the producer adds the tasks to the backlog
   (`TECH`/`ECO`/area IDs) and work continues with `/dev-task`, then `/qa-pass`.

## Report

The Head of Studio provides KPI numbers; `publishing-lead` (with `analytics-engineer`) fills Results by
cohort and market and recommends iterate (which hypotheses, A/B tests) / go to launch / stop. Decision →
file and `active.md`; next step `/gate-check soft-launch` when the targets are met.
