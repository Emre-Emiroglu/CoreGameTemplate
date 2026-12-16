---
name: brainstorm
description: Concept phase of the GameStudioKit studio — turns the Head of Studio's idea (or no idea) into three distinct concept pitches from the creative-director, a feasibility note from the technical-director, the Head of Studio's choice, and Studio/Design/concept.md. Use when starting a new game, exploring game ideas, comparing concepts, or rewriting the concept of an existing game.
argument-hint: "[idea, genre or constraint]"
---

# /brainstorm

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). Read
`Studio/head-of-studio.md` first (genre, platforms, art style, rigor, document language).

## 1. Frame the idea

If `Studio/Design/concept.md` exists, say so and ask whether to start a new concept (the old one is
renamed `concept-<yyyy-mm-dd>.md`) or refine the current one.

Ask one AskUserQuestion round (skip what the argument or profile already answers):
- **Starting point** — a specific idea (via "Other") / a genre or mechanic to explore / surprise me.
- **Target player and session** — e.g. hyper-casual 30–60 s sessions / hybrid-casual 2–5 min with
  meta progression / casual puzzle 5–10 min / midcore.
- **Constraints** — scope (prototype in days / weeks / months), team (solo / small), monetization model
  (ads / IAP / hybrid / premium / none yet).
- **References** — games or feelings to aim for (free text), "none".

## 2. Pitches, then feasibility

The feasibility note needs the pitches, so these run one after the other:
1. `creative-director`: three genuinely different pitches in its pitch format and a recommendation; no
   file written. The brief includes the Head of Studio's answers verbatim and the profile's platforms
   and art style.
2. `technical-director`, with the pitches attached: per pitch, effort (S/M/L/XL), main technical risk,
   stack fit and generation needs (2D/3D/audio); no file written.

## 3. Choose

Present the pitches side by side in the Head of Studio's language: hook, fantasy, first 30 seconds,
pillars, why it sells, feasibility and effort, biggest risk; the creative-director's recommendation
first. Ask with AskUserQuestion: pick one / combine (via "Other") / new round with feedback.
At most three rounds; then ask the Head of Studio to describe the idea directly.

## 4. Write the concept

After the choice (and approval of the file write per `approvals.studio_documents`), delegate to
`creative-director` with `Write: Studio/Design/concept.md` and the template
`.claude/gamestudiokit/templates/concept.md`, in `document_language`, depth by rigor. Include the
technical-director's risks in the "Risks" section.

## 5. Record and next step

Update `Studio/Production/active.md`: phase Concept, the chosen concept as a decision, next step
`/gate-check concept`.
