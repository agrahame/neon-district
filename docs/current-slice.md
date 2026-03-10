# Current Slice

This file is the source of truth for the next implementation step.

## Current target
- Slice: Slice 2
- Name: Player pressure levers
- Status: Ready to implement

## Why this is next
Slice 1 established the base simulation loop, API surface, and local dashboard. The next missing capability is player agency: the user needs to be able to change district conditions and observe tradeoffs on the following day.

## Exact implementation checklist
- Add persistent district-wide intervention state to the simulation world:
  - surveillance level
  - public funding
  - crackdown posture
  - media pressure
- Replace the current `apply_intervention` placeholder with real updates to those levers.
- Make `advance_day` incorporate those levers into deterministic world changes:
  - surveillance should suppress some unrest/crime pressure while increasing fear-like pressure represented in unrest/support tradeoffs
  - public funding should improve stability and reduce scarcity pressure at a cost to elite/corporate comfort
  - crackdown posture should reduce short-term disorder but lower support for civic legitimacy
  - media pressure should affect faction support and the tone of the daily summary
- Add a “what changed today” summary derived from state deltas, not just the raw resource line.
- Update the UI to:
  - display current intervention levels
  - let the player change each district-wide lever
  - show the daily change summary clearly after advancing the day
- Add tests for:
  - intervention payload application
  - deterministic next-day effects from levers
  - visible summary output after day advance

## Acceptance criteria
- The player can change all four district-wide levers from the UI.
- Applying a lever changes simulation state in a way visible on the next day.
- The resulting tradeoff is legible in world stats, faction sentiment, or summary text.
- Seeded determinism still holds for identical inputs.

## Completed previously
- Slice 1 is complete.
- The project already has:
  - `SimulationService` and initial interfaces
  - default scenario with zones and factions
  - local HTTP server
  - static dashboard
  - tests covering seeded determinism and day advancement

## Files likely to change next
- `/Users/agrahame/Dev/neon-district/neon_district/sim.py`
- `/Users/agrahame/Dev/neon-district/neon_district/server.py`
- `/Users/agrahame/Dev/neon-district/neon_district/static/app.js`
- `/Users/agrahame/Dev/neon-district/neon_district/static/index.html`
- `/Users/agrahame/Dev/neon-district/tests/test_sim.py`

## Update rule after completion
When Slice 2 is done:
- mark Slice 2 complete in `docs/roadmap.md`
- change this file to Slice 3 with a fresh checklist
- update README milestone text if needed

