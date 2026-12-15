---
name: marketability-test
description: Marketability (CPI/creative) test workflow of the GameStudioKit studio — the publishing-lead plans a test of whether the game's concept attracts players (creatives, markets, budget, KPI targets such as CTR, IPM, CPI), the ua-creative-producer (if the module is on) designs the creatives, the Head of Studio runs the campaign, and the results become a continue/iterate/stop recommendation in Studio/Publishing/marketability-test.md. Use before or during the prototype phase to validate a concept with ads, or to plan creative tests.
argument-hint: "[plan | report]"
---

# /marketability-test

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Campaigns,
budgets, ad accounts and publisher contacts are the Head of Studio's; agents plan and analyse.

## Plan

1. Inputs: `Studio/Design/concept.md`, the profile's `publishing` block (publisher, if any), `kpis.md`.
2. Delegate to `publishing-lead` (Write: `Studio/Publishing/marketability-test.md` from
   `publishing-phase.md`, and `kpis.md` targets as proposals): goal, markets, budget range, duration,
   targets, the creatives needed. If `modules.ua_creative_producer` is on, the lead briefs
   `ua-creative-producer` (Write: `Studio/Publishing/ua/creatives.md`) for 3–5 concepts; otherwise the
   lead writes the creative briefs itself.
3. Ask the Head of Studio to approve targets, budget and creatives (AskUserQuestion). Production of
   creatives: captures by the Head of Studio following the shot lists; generated parts through
   `/generate-asset` batches.

## Report

1. The Head of Studio provides results (numbers, exports, screenshots).
2. `publishing-lead` fills the Results and Learnings, with sample sizes, and recommends continue /
   iterate (which hook or concept) / stop.
3. The Head of Studio decides; record it in the file and `active.md`.
