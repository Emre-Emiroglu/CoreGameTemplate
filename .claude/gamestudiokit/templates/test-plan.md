# Test plan

> Owner: qa-lead · Status: Draft | Approved (<date>) · Testing mode: <manual | critical | full>

## Scope
What is tested in this milestone, what is not (and why).

## Test types
| Type | What | Who / how | When |
|---|---|---|---|
| Manual task checks | Each task's manual test checklist | Head of Studio | Every task |
| EditMode *(critical/full)* | Logic: models, controllers, rules, formulas | Programmers (per task), Unity CLI | Every task with tests |
| PlayMode / integration *(full)* | Flows: boot → menu → game → result, save/load, panels | test-automation-engineer | Every milestone, CI |
| Smoke | App starts, core loop playable, no errors in log | qa-tester checklist, Head of Studio on device | Every build |
| Regression | Earlier milestones' criteria still hold | qa-tester + automated suites | Every milestone |
| Device / performance | Frame time, memory, heat, load times on target devices | Head of Studio with checklist, performance-engineer | Milestones, before release |
| Playtest | Fun, clarity, FTUE | `/playtest` | Prototype and later |

## Device matrix
| Tier | Device | OS | Owner |
|---|---|---|---|

## Smoke suite
1. Fresh install → first launch → FTUE completes.
2. …

## Regression suite
Per milestone, the acceptance criteria that must keep passing (link the backlog/system docs).

## Entry and exit criteria
- **Entry**: all milestone tasks `done`, build compiles, automated suites run.
- **Exit (sign-off)**: no open critical/major bugs; smoke and regression pass; automated suites green (if any);
  performance inside `Studio/Technical/budgets.md` on the low tier.
