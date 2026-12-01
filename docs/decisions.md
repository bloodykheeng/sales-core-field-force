# SalesCore: decisions

What was settled, when, why, and where the detail lives. Newest first. Read it before reopening a question; add to it
whenever a choice is made.

| Date | Decision | Why | Detail |
| --- | --- | --- | --- |
| 1 Dec 2026 | **SalesCore is Nexa AI's product; New Wave builds it behind the scenes and is paid by Nexa AI.** Nothing New Wave appears in the product, the prototype or the pitch; the deck may present it as Nexa AI's platform | Bloodykheeng: "we New Wave build, but SalesCore will be for Nexa; we are just behind the scenes, they pay us" | [CLAUDE.md](../CLAUDE.md) |
| 1 Dec 2026 | **Every build checks its text** (`_src/check_text.py`): nothing past the screen's edge, out of its box, or running into another text; colours in Nexa's palette everywhere (stages blue, teal, green; dark green text on green cards) | Bloodykheeng: "is the mockup in the correct colours, also I see some words overflowing" | [README.md](../README.md) |
| 1 Dec 2026 | **SalesCore is sold as one product but delivered as a configured core plus an industry pack plus client tailoring, built on the Letshego base.** Not one screen-for-everyone package, and not a fresh build per client | Bloodykheeng: "it's hard to make a general solution that serves all client needs... we come up with a mockup that they can use to pitch, and if clients agree we come and collect requirements, then customise building on Letshego architecture to meet their needs, and deliver in a month or so". Competitors (BeatRoute, FieldEZ) also sell per industry with configurable workflows; writing on vertical software says one horizontal product ends in endless customisation | [brainstorm.md](brainstorm.md) |
| 1 Dec 2026 | **The prototype comes first, then a new deck built from its screens** (not a patch of the Nexa AI deck) | Bloodykheeng: "we shall need a more updated presentation, theirs may have things that don't connect well and may make us look bad or lose out" | [review-of-nexa-deck.md](review-of-nexa-deck.md) |
| 1 Dec 2026 | **Brand: "SalesCore" in Nexa AI's colours** (navy `#1B2A4A`, green `#2DBE6C`, teal `#13827F`), its own mark (ring and core on a green disc) | So the deck and the prototype read as one product Nexa AI sells (bloodykheeng's choice of the recommended option) | [README.md](../README.md) |
| 1 Dec 2026 | **Features we do not have yet are sold honestly as "available on demand, after assessment"**, in words buyers like: AI insights, mobile money and ERP integration, e-signatures, face verification. Tracking is described as what we have: GPS-verified check-ins and a map of where each person worked (no live tracking) | Bloodykheeng: "some things are availed based on demand and we can do them: AI, mobile money, e-signatures... after assessing someone, not everyone needs them; sales people use words people like to hear, like AI... live route tracking: we use our GPS and one sees it on a map already, that's the same, so be wise" | [review-of-nexa-deck.md](review-of-nexa-deck.md) §3 |
| 1 Dec 2026 | **The prototype starts from the Letshego prototype** (Python-generated SVG screens and a clickable viewer), rebranded; lending is the complete worked example, other sectors follow | The Letshego screens are agreed, built and proven; rebuilding from scratch would waste the work | [README.md](../README.md) |
| 1 Dec 2026 | **Decisions, brainstorms and reviews are recorded in this repo's `docs/`** | Bloodykheeng: "record decisions and brainstorm in there for easy future referencing" | this file |

## Still open

| Question | Blocks | Leaning |
| --- | --- | --- |
| Which sectors get a full pack in the prototype after lending: distribution and NGO, as the deck's slides 7 and 8 suggest? | The industry switch | Distribution (orders, stock, outlets) and NGO (beneficiaries, survey forms): two more packs cover most prospects named in the deck |
| One deployment per client, or one shared system for many clients? | Pricing, hosting, a bank's due diligence | One deployment per client at first (data separation is easy to explain to a bank); a shared multi-client system once there are several clients |
