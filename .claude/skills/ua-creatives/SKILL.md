---
name: ua-creatives
description: UA creative workflow of the GameStudioKit studio (optional module ua_creative_producer) — the ua-creative-producer writes ad concepts with hooks, storyboards and shot lists in Studio/Publishing/ua/creatives.md (UA-NNN), the Head of Studio captures gameplay, generated parts go through approved /generate-asset batches, and creative results (CTR, IPM, CPI) drive the next round. Use to make or iterate on ad creatives, playable ad concepts, or store videos. Requires modules.ua_creative_producer.
argument-hint: "[concepts | iterate | report]"
---

# /ua-creatives

Run in the main session (producer). Follow the studio protocol (`studio-protocol` skill). If
`modules.ua_creative_producer` is off or the agent is missing → protocol "Missing agents" (offer to switch
the module on in the profile).

1. **Concepts**: delegate to `ua-creative-producer` (Write: `Studio/Publishing/ua/creatives.md`, template
   `ua-creatives.md`): 3–5 concepts with hooks, storyboards, formats, what is captured vs generated. Ads
   show the real game.
2. **Choose**: the Head of Studio picks concepts (AskUserQuestion).
3. **Produce**: shot lists for the Head of Studio's captures (Unity Recorder or device recording); generated
   stills/video/music through `/generate-asset` batches; where media files live (outside `Assets/`) is the
   Head of Studio's call.
4. **Report**: with the numbers the Head of Studio provides, the producer of creatives fills Results and
   proposes the next round (new hooks first). Update `active.md`.
