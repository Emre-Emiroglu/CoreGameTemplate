# Analytics

> Owner: analytics-engineer · SDKs: from the profile's `publishing.sdks` (behind interfaces).

## Consent
Where consent is required (GDPR/UK CMP, iOS ATT), what is sent before and after it.

## Event taxonomy (v1)
| Event | When | Parameters (name: type — allowed values) | KPI / question |
|---|---|---|---|
| `level_start` | Level begins | `level: int`, `attempt: int` | funnel, difficulty |
| `level_complete` | Level won | `level: int`, `duration_s: int`, `stars: int` | progression |
| `level_fail` | Level lost | `level: int`, `reason: string` | difficulty spikes |
| `tutorial_step` | FTUE step done | `step: int` | FTUE funnel |

Rules: `snake_case`, past or present tense consistently, parameter names reused across events, no
personal data, version bump when an event changes meaning.

## Remote config
| Key | Type | Default (shipped) | Used by | Notes |
|---|---|---|---|---|

## A/B tests
| Test | Hypothesis | Variants (key values) | Primary metric | Status |
|---|---|---|---|---|

## Dashboards
Which KPIs, where, who reads them.
