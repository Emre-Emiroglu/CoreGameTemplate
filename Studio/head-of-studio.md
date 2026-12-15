---
# Head of Studio profile. The studio reads this file first in every session.
# /studio-start fills it in with you; edit it any time. GameStudioKit never overwrites it.
studio_name: ""
head_of_studio: ""            # how the studio addresses you
language: en                  # language the studio talks to you in
document_language: en         # language of studio documents under Studio/ (agent and skill files stay English)
stack_profile: core-game-template   # core-game-template | generic-unity
rigor: minimal                # minimal | standard | full
testing: manual               # manual | critical | full — how much automated test code the studio writes
art_style: both               # 2d | 3d | both
platforms: [android, ios]
genre: ""
project:
  state: template             # new | existing | template
  unity_project: core-game-template   # Unity project folder relative to the repository root ("." when it is the root)
  unity_version: 6000.7.0f1
modules:                      # optional agents and departments
  ua_creative_producer: false
  network_programmer: false
  ai_programmer: false
  narrative_localization: false
generation:
  providers: [local]          # order of preference: ludo | meshy | elevenlabs | unity-ai | local (local = free placeholders, always available)
  paid_approval: batch        # batch (one approval per batch) | every-call | within-budget
  budget_per_session:         # credits per provider per session; a batch that would pass it stops and asks (0 = no paid credits without asking)
    ludo: 0
    meshy: 0
    elevenlabs: 0
publishing:
  publisher: ""               # publisher name, or empty when self-publishing
  stores: [google-play, app-store]
  sdks:                       # chosen per role; the game talks to interfaces, adapters wrap these
    analytics: ""             # e.g. firebase, gameanalytics, a publisher SDK
    ads: ""
    iap: ""                   # e.g. unity-iap
    remote_config: ""
    crash_reporting: ""
approvals:
  gates: head-of-studio       # every gate is approved by you
  studio_documents: ask       # ask | auto  (writes under Studio/)
  code_and_assets: ask        # ask | auto  (writes under Assets/, Packages/, .claude/)
  commits: ask                # the studio never commits or pushes without your instruction
---

# Notes for the studio

Anything the studio should always know: your taste, references you like, things to avoid,
publisher requirements, deadlines.
