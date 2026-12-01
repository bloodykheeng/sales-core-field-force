# The SalesCore pitch deck (for Nexa AI)

`build.js` writes **SalesCore Field Force - Nexa AI.pptx** (14 slides, 16:9, Nexa navy and green, speaker notes on
every slide) from real screens of this prototype. The finished file lives outside this public repo:
`D:\coding\new wave\sales core field force\deck\`.

## Rebuild

1. Render the screenshots at 2x into a folder `img/` beside `build.js` (headless Chrome,
   `--force-device-scale-factor=2`, window 1920x1080 for web, 360x800 for phones): `dashboard.png` (web/01),
   `app-home.png` (mobile/m3), `app-record.png` (mobile/m9), `app-form.png` (mobile/m10), `dist-home.png` (d2),
   `ngo-home.png` (n2), `dist-order.png` (d4), and `mark.png` from `mark.svg` (512x512, transparent).
2. `npm install pptxgenjs`, then
   `NODE_PATH=<that node_modules> SKILL_DIR=<the pptx skill folder> node build.js "<output .pptx>"`
   (the pptx skill's `scripts/apply_theme.js` writes the theme colours).
3. Check: the skill's `scripts/office/validate.py` must pass; render every slide through PowerPoint
   (`Slides.Item(i).Export(path, "PNG", 1600, 900)` over COM) and look at each one.

## Content rules (docs/decisions.md, docs/review-of-nexa-deck.md)

- Nexa AI's storyline; only what exists is drawn or claimed as existing.
- Unbuilt items are on the "Tailored on request" slide (AI insights, mobile money, core banking / ERP / CRM,
  e-signatures, face verification, incentive rules).
- Tracking = GPS-verified visits; no live tracking.
- Two slots are left for Nexa AI to fill: the setup fee (slide 13) and the contact line (slide 14).
