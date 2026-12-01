# Handoff — SalesCore prototype rebranded from Letshego, docs and text check; next the industry switch
_Date: 2026-12-01 16:40 · Author: Claude_

## Goal
Turn the Letshego Field Sales prototype into the SalesCore pitch prototype for Nexa AI, record the strategy, then build
the industry switch and a new deck.

## Status
Rebrand done and live; industry switch and the new deck not started.

## What changed
- Copied the Letshego prototype (`D:\coding\new wave\letshego\mockups`) into this repo, without git history, previews
  or Letshego's internal briefing.
- `_src/kit.py`: Nexa palette (BRAND navy `#1B2A4A`, YELLOW slot = green `#2DBE6C`, TEAL `#13827F`, VIOLET slot = Nexa
  blue `#3A7BD5`, BLUE `#2E5FA8`); stages Prospect blue, Lead teal, KYC green; new mark (`triangle()` now draws the
  ring-and-core mark; `logo_mark`, `wordmark` "SalesCore").
- `_src/theme.py`: dark-mode KEEP list for the new greens; `_src/mobile.py`: splash rings and "by Nexa AI", hero card
  text in dark greens; `_src/web.py`, `web2.py`, `build.py`: all Letshego words and colours replaced.
- `_src/check_text.py` (new) and `build.py` run it: text past the screen edge, out of its box, or overlapping. Fixed
  the two it found (the phone sign-in's Google line, the "Mbuya" label under a map legend).
- `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`, `og-image.png` (from `_src/og.html`), `index.html`.
- `docs/brainstorm.md`, `docs/decisions.md`, `docs/review-of-nexa-deck.md`; `CLAUDE.md`; this note.
- `.vercelignore`: `docs` and `*.md` added (they were being served publicly on Vercel).

## Uncommitted / in-flight
- None after this commit.

## Next steps
1. **The industry switch.** In `_src/sectors.py` (new): Distribution and NGO versions of four screens each (manager's
   overview, field person's home, a record: outlet / household, a capture form: order / survey), reusing `web.shell`
   (give it optional `nav`, `search`, `app_who` parameters; today it reads the global lending `NAV`) and
   `mobile.phone`, `home_top`, `hero_card`, `stat_cards`, `bottom_nav` (add roles to `mobile.NAV_ITEMS`). Keys `d..`
   and `n..`; `build.py` adds a `sector` to each screen and the viewer gets a Sector selector (Lending, Distribution,
   NGO) that limits arrows, the list and the Web/App buttons to that sector.
2. **The new deck** for Nexa AI: their storyline (problem, platform, a day in the field, app, dashboard, sectors,
   before/after, controls, timeline, pricing, why, next steps) with real screens rendered from this prototype, our
   strengths stated (review §2) and unbuilt items worded as "on request" (review §3).
3. Ask the user to make the GitHub repo private (it is public; docs hold internal reasoning).

## Decisions settled this session
See [docs/decisions.md](../../docs/decisions.md) (1 Dec 2026 rows): configured core + industry pack + tailoring;
prototype first, then a new deck; Nexa colours; unbuilt features "on request after assessment"; SalesCore is Nexa AI's,
New Wave behind the scenes; every build checks its text.

## Still open
| Question | Blocks | Recommendation |
| --- | --- | --- |
| Which sectors after lending | The switch | Distribution and NGO (the deck's slides 7 and 8) |
| One deployment per client or shared | Pricing, hosting | One per client first |
| Repo public or private | Exposure of docs | Private (Vercel works with private repos) |

## Gotchas & context
- `build.py` filters by **function name** (`m01_splash`), not file name; a filtered build skips `prototype.html`.
- Write multi-line Python with the file tool, not a Bash heredoc with nested quotes (it broke twice); the first kit
  rebrand duplicated a block because `s.index("def para(")` matched the SVG method first: search after the start.
- Previews: `python build.py --png <fn-name-part>`; read the PNG before saying a screen is done.

## Where the record lives
- `CLAUDE.md`, `README.md`, `docs/`. Letshego's own repos and notes: `D:\coding\new wave\letshego\letshego-workspace`.

## How to verify
- `cd _src && python build.py` ends with "Text check: no problems."
- https://sales-core-field-force.vercel.app/prototype.html after a push; `docs/decisions.md` there must answer 404.
