# Gate criteria and review record

`/gate-check` reads only the section of the gate it runs, and copies the "Gate review record" format.
Reviewers judge each criterion: met / partly met (CONCERNS) / not met (FAIL).

## concept
Moves to: GDD. Document: `Studio/Design/concept.md`.
- Vision and hook are one or two sentences each and specific to this game.
- 3–5 pillars, each able to rule a feature out.
- Core loop names the core verb, feedback, reward, fail state and reason to replay.
- First 30 seconds are described concretely and fit the target session length.
- Target player and platforms match the Head of Studio profile.
- Biggest risks are named, with the technical-director's feasibility note.
- The game is original: no other game's name, characters, art, music or levels are recreated.

## gdd
Moves to: TDD. Documents: `Studio/Design/gdd.md` and system documents.
- Every system serves at least one pillar; nothing in the GDD contradicts `concept.md`.
- Core loop, controls, progression, economy (if any), FTUE/tutorial, fail/win and level flow are specified
  well enough to build without guessing.
- Tunable values are listed with starting numbers and where they live (data, not code).
- Scope fits the profile's rigor and the agreed milestone; cut candidates are marked.
- Open questions are either answered or explicitly deferred with an owner.

## tdd
Moves to: Backlog. Documents: `Studio/Technical/tdd.md`, `Studio/Technical/adr/`.
- Every GDD system maps to the stack profile (scopes/contexts, signals/events, layers, data, persistence).
- Budgets exist for the target devices (frame time, memory, build size, draw calls) and the design fits them.
- Expensive-to-reverse decisions have ADRs.
- Technical risks have owners and mitigation or a spike planned.
- Test approach follows the profile's `testing` mode (what is automated, what is checked by hand, playtests).

## prototype
Moves to: Soft Launch. Evidence: playable build, backlog status, QA pass with sign-off, playtest report.
- The core loop is playable end to end on a target device and meets the frame budget.
- First-session experience (FTUE) works without explanation.
- No open critical or major bugs; automated tests pass where the testing mode has them.
- Analytics events needed for soft-launch KPIs are defined in `Studio/Publishing/analytics.md` and
  implemented behind the analytics interface.
- Art and audio in the build are approved or knowingly placeholders.

## soft-launch
Moves to: Launch. Evidence: KPI report, release checklist.
- KPIs (retention D1/D7, session length, CPI or equivalent, crash rate, monetization) meet the targets the
  Head of Studio set, or the gap has an accepted plan.
- Store, privacy (ATT/GDPR) and platform compliance items are done.

## launch
Moves to: LiveOps. Evidence: release checklist, store listing, live-ops plan.
- Release checklist complete; rollback plan exists.
- Live-ops plan for the first weeks (events, updates, monitoring) is agreed.

## Gate review record

```
# Gate review: <gate> — <yyyy-mm-dd>
- Rigor: <minimal|standard|full>
- Documents reviewed: <path (last modified)>, …

## Verdicts
| Reviewer | Verdict | Key findings |
|---|---|---|

## Findings
### <reviewer>
- <section> — <issue> — <why it matters> — <fix>

## Recommendation
Pass | Pass after answers | Pass only if concerns accepted | Do not pass — <one line why>

## Head of Studio decision
<Approved | Approved with concerns accepted | Rejected> — <date> — <note>
