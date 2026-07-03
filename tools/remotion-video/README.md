# ai-drug-discovery-series videos (Remotion)

Code-driven video for all 6 episodes, built with [Remotion](https://github.com/remotion-dev/remotion)
(React + TypeScript). The slide component library (`src/slides/`) and
narration pipeline (`scripts/gen_audio.py`, Kokoro TTS) are reused directly
from the `mcp-apps-series` project — same proven approach, new content.

## Layout

- `content/*.json` — one file per episode, slide specs + narration scripts.
  After running the audio script, each slide also gets `audioFile` and
  `durationInFrames` (at 30fps).
- `src/slides/*.tsx` — reusable slide components (title, text, bullets,
  steps, twoColumn, grid, table, glossary, roadmap, partners, layers,
  sequence).
- `src/Episode.tsx` / `src/Root.tsx` / `src/SlideRouter.tsx` — generic
  composition wiring, one `Composition` per episode.
- `scripts/gen_audio.py` — generates narration WAVs via the Kokoro TTS venv
  at `../render/.venv` and writes `audioFile`/`durationInFrames` back into
  each content JSON.
- `scripts/check_sync.py` — verifies every slide's audio fits its allocated
  slot (no clipping, no excessive dead air).
- `public/audio/` — generated WAVs (gitignored, regenerate with the script).
- `out/` — rendered MP4s (gitignored, regenerate with `npx remotion render`).

## Regenerating everything from scratch

```bash
# 1. Narration audio + durations (uses the Kokoro venv in ../render/.venv)
../render/.venv/bin/python scripts/gen_audio.py

# 2. Verify sync
../render/.venv/bin/python scripts/check_sync.py

# 3. Render one episode
npx remotion render 00-series-overview out/00-series-overview.mp4

# ...or preview interactively
npx remotion studio
```

## Setup notes

- `tools/render/.venv` needs `kokoro-onnx`, `soundfile`, `numpy` (see
  `mcp-apps-series/tools/render` for the original setup — model weights
  were copied over rather than re-downloaded).
- Node/npm via `nvm` (see `mcp-apps-series` history) — this project has no
  Node-specific setup beyond `npm install`.
