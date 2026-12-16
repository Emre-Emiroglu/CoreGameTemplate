# SYS-<NN> <System name>

> Owner: <designer agent> · GDD: `Studio/Design/gdd.md` §5 · Status: Draft | In review | Approved
> Sections marked *(standard+)* may be omitted at `minimal` rigor.

## Purpose
What the system does for the player and which pillar it serves. One paragraph.

## Player experience
What the player sees, does and feels, from their point of view.

## Rules
Numbered, testable statements. Each rule is something QA can check.
1. …

## States and transitions
States, what triggers each transition, what happens on enter/exit. A table or Mermaid state diagram.

## Data and tunables
| Name | Type | Start value | Range | Notes |
|---|---|---|---|---|

Formulas written out (e.g. `reward = base × (1 + 0.1 × level)`), with a worked example.

## Interactions
Other systems this one reads from or affects, and the events that connect them (named in design
language; Engineering maps them to signals/events in the TDD).

## Feedback
Visual, audio and haptic feedback per event.

## Edge cases
What happens on interruption, app pause/resume, lost connection, invalid input, zero/maximum values,
saving mid-action.

## Acceptance criteria
How we know the system is done — the checks QA and the backlog tasks will reuse.
- [ ] …

## Balance notes *(standard+)*
Expected curves, simulations or spreadsheets, and the reasoning behind starting values.

## Alternatives considered *(full)*
Options rejected and why.

## Open questions
