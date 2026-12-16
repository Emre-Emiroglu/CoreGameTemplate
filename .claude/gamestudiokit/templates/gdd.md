# <Working title> — Game Design Document

> Owner: game-designer · Status: Draft | In review | Approved (gate: gdd, <date>)
> Concept: `Studio/Design/concept.md` (vision and pillars live there; this document does not repeat them).
> Sections marked *(standard+)* may be omitted at `minimal` rigor. Complex systems get their own
> document in `Studio/Design/systems/<system>.md`; this GDD then keeps a short summary and a link.

## 1. Overview
Two or three sentences: the game as the player experiences it. Platforms, orientation, session length.

## 2. Pillar check
| Pillar (from concept) | How this design serves it |
|---|---|

## 3. Core loop
Moment-to-moment action → feedback → reward → progression. The core verb, the fail state, the reason
to play again. A diagram (text or Mermaid) when it helps.

## 4. Controls and camera
Input per platform (tap, swipe, drag, hold, virtual joystick…), camera behaviour, responsiveness
targets (e.g. input → feedback under 100 ms).

## 5. Systems
One row per system. Rigor `minimal`: a system document only for complex systems.

| ID | System | Summary | Pillar | Document | Priority |
|---|---|---|---|---|---|
| SYS-01 | <name> | one line | <pillar> | `systems/<system>.md` or "this GDD §5.1" | Must / Should / Could |

### 5.1 <Simple system specified inline>
Rules, states, numbers, edge cases — the same headings as the system template, kept short.

## 6. Game flow and screens
Boot → menus → gameplay → result → back. Every screen/panel the player can see, how they connect,
what each shows. UX details (wireframes, states) are owned by ux-designer in `Studio/Design/ux.md`.

## 7. Progression and levels
How difficulty and content grow: level structure, unlocks, pacing curve, level count for the
milestone. Level designs live in `Studio/Design/levels/`.

## 8. Economy *(when the game has currencies or rewards)*
Currencies, sources and sinks, rewards and prices. Detail and tuning sheets are owned by
economy-designer in `Studio/Design/economy.md`.

## 9. FTUE and onboarding
The first session step by step: what is taught, when, how (show, don't tell), when the tutorial ends.

## 10. Feedback and juice
What the player sees, hears and feels on key events (hit, reward, fail, level up): VFX, SFX, haptics,
camera, UI animations. Inputs for Art, Technical Art and Audio.

## 11. Tunables
Every number a designer will tune, its starting value and where it lives (settings asset, remote
config). No magic numbers in code.

| Name | Value | Unit | System | Lives in |
|---|---|---|---|---|

## 12. Content list *(standard+)*
Levels, characters, items, UI screens, VFX, SFX, music — with counts for the milestone. Feeds the art,
audio and generation specs.

## 13. Monetization and analytics hooks *(standard+)*
Placements (rewarded, interstitial, IAP offers) and the events the design needs measured. Provisional
until the Publishing department reviews it.

## 14. Scope and cut list
What is in the current milestone, what is deferred, what gets cut first if time runs out.

## 15. Open questions
| # | Question | Owner | Needed by |
|---|---|---|---|
