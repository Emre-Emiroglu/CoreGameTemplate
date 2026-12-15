---
name: gate-check
description: Runs a phase gate of the GameStudioKit studio — collects verdicts (PASS / CONCERNS / FAIL) from the reviewers the rigor level requires, writes the gate review to Studio/Production/gates/, and asks the Head of Studio to approve or reject moving to the next phase. Use when a phase's documents look complete, before moving from Concept to GDD, GDD to TDD, TDD to backlog, prototype to soft launch, or soft launch to launch, or when the user asks whether the project is ready for the next phase.
argument-hint: "<concept|gdd|tdd|prototype|soft-launch|launch>"
---

# /gate-check

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Gates are
**always** approved by the Head of Studio; reviewers only recommend.

## 1. Which gate

Argument, or infer from `Studio/Production/active.md` and confirm. Gate criteria are in
`.claude/gamestudiokit/templates/gate-review.md` under the gate's heading — read only that section.

| Gate | Moves to | Required documents | Owner-reviewer |
|---|---|---|---|
| `concept` | GDD | `Studio/Design/concept.md` | creative-director |
| `gdd` | TDD | `Studio/Design/gdd.md` (+ system docs) | creative-director |
| `tdd` | Backlog | `Studio/Technical/tdd.md`, ADRs | technical-director |
| `prototype` | Soft Launch | playable build, backlog status, QA pass (`Studio/QA/passes/`), playtest report | qa-lead + both directors |
| `soft-launch` | Launch | `Studio/Publishing/soft-launch.md` (KPI results), release checklist | publishing-lead + both directors |
| `launch` | LiveOps | release checklist, store listing, `liveops.md` | publishing-lead + qa-lead + both directors |

A required document is missing → stop, say which, and name the workflow that produces it.

## 2. Reviewers by rigor

- `minimal`: the owner-reviewer (for the last three gates: the first one listed).
- `standard`: both directors.
- `full`: both directors and the department leads whose documents are under review (when installed).

Delegate all reviews **in parallel**. Each brief names the gate's criteria section and the documents
(by path); reviewers write nothing and return the standard hand-back with, in its Summary, a verdict
line `Verdict: PASS | CONCERNS | FAIL` and findings (section, issue, why, fix).

## 3. Write the gate review

Write `Studio/Production/gates/<gate>-<yyyy-mm-dd>.md` from the template's "Gate review record" section:
gate, date, rigor, documents reviewed (with their last-modified date), each reviewer's verdict and
findings, the combined recommendation, and an empty "Head of Studio decision" line. This file is the
producer's; no approval is needed to write it, but say that you wrote it.

Combined recommendation by rigor (protocol section 6):
- any FAIL → **Do not pass**;
- CONCERNS: `minimal` → **Pass**, list them; `standard` → **Pass after answers**; `full` → **Pass only if
  the Head of Studio accepts each concern**;
- all PASS → **Pass**.

## 4. Decision

Present the verdicts and findings in the Head of Studio's language and ask with AskUserQuestion:
Approve the gate / Approve with listed concerns accepted / Reject (fix first). Record the answer in the
gate review's decision line with the date. Never pass a gate without this answer.

## 5. After the decision

- **Approved** → update `active.md`: new phase, the decision, the next step — `concept` → `/gdd`,
  `gdd` → `/tdd`, `tdd` → `/backlog`, then `/dev-task`; `prototype` → `/soft-launch`,
  `soft-launch` → `/launch`, `launch` → `/liveops`.
- **Rejected** → turn FAIL findings and unanswered concerns into a short fix list in `active.md`, with
  owners, and offer to start the first fix.
