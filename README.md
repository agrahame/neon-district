# neon-district

Neon District is a local cyberpunk district simulation prototype.

## Project memory

This repo is set up so a new agent session can recover state without chat history.

- Roadmap: [docs/roadmap.md](/Users/agrahame/Dev/neon-district/docs/roadmap.md)
- Current task source of truth: [docs/current-slice.md](/Users/agrahame/Dev/neon-district/docs/current-slice.md)
- Session startup instructions for agents: [AGENTS.md](/Users/agrahame/Dev/neon-district/AGENTS.md)

## Slice 1

This repository currently implements the first roadmap slice:

- Python simulation core
- Minimal local web dashboard
- Seeded runs with deterministic day advancement
- District stats, faction state, zone state, and raw event log

Current status: Slice 1 is complete. Slice 2 is the next implementation target.

## Run it

```bash
python3 -m neon_district
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000).

## Test it

```bash
python3 -m unittest discover -s tests
```
