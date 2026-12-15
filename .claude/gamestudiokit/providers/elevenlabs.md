# Provider: ElevenLabs

Sound effects, music and voice (text to speech, voice design). Use ElevenLabs' **hosted MCP server**.
(The local `elevenlabs-mcp` server was archived in August 2026 — do not set it up.)

## Setup (Head of Studio)

- `claude mcp add --transport http --scope project elevenlabs https://api.elevenlabs.io/v1/mcp`, then sign
  in with `/mcp` (OAuth, no key stored).
- Optional REST fallback: an API key in the environment variable `ELEVENLABS_API_KEY` (never in the
  repository). The free tier has a monthly credit allowance; commercial use depends on the plan.

## Use

- List the server's tools with `/mcp` the first time and note in the session which tools generate sound
  effects, music and speech; tool names can change.
- Save results as files in the staging folder. If a tool returns a URL, download it with `curl -L -o`;
  if it returns audio content, write it to the file.
- If the hosted server cannot deliver a file, use the REST API with `ELEVENLABS_API_KEY` (check the
  current API reference for the endpoint and fields before the first call), e.g. sound effects:

```bash
curl -sS -X POST https://api.elevenlabs.io/v1/sound-generation \
  -H "xi-api-key: $ELEVENLABS_API_KEY" -H "Content-Type: application/json" \
  -d '{"text": "<description from the audio spec>", "duration_seconds": 1.5}' \
  -o "$S/<id>.mp3"
```

- Specs give duration, loop yes/no and mood; generate 2–3 variations for important sounds and let the
  audio lead pick.
- Cost: estimate from the plan's credits per second/character and show it in the batch.
