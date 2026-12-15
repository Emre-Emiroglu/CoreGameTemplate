---
name: liveops
description: Live-ops workflow of the GameStudioKit studio — the publishing-lead keeps the live-ops plan and calendar (events, content updates, remote-config changes, A/B tests) in Studio/Publishing/liveops.md, reads the KPI and crash numbers the Head of Studio provides, and turns decisions into backlog tasks, asset lists and remote-config changes. Use after launch for the weekly live-ops review, planning events or updates, deciding A/B tests, or reacting to a KPI drop or crash spike.
argument-hint: "[review | plan <event or update>]"
---

# /liveops

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill).

## Review (weekly)

1. Ask the Head of Studio for this period's numbers (KPIs, crash-free users, ANR, revenue, notable store
   reviews) — pasted, exported or summarised.
2. Delegate to `publishing-lead` (Write: `Studio/Publishing/liveops.md` results section and `kpis.md`
   results log): compare with targets and last period, flag anomalies, recommend actions (fix, tune via
   remote config, event, A/B test) with expected impact; crashes → `/bug`.
3. Ask the Head of Studio which actions to take.

## Plan an event or update

`publishing-lead` drafts it in the calendar (goal KPI, content, remote config, A/B design); the producer
splits it: design changes → `/gdd`, assets → `/asset-list`, code → backlog tasks, release → `/launch` for an
update. Remote-config changes are made by the Head of Studio in their console from the agents' list.
