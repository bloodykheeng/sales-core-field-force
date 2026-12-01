# SalesCore: one product for everyone, or a build per client? (brainstorm, 1 Dec 2026)

Eisah (Nexa AI) wants a general field force solution, "SalesCore", to sell to many kinds of organisation: lenders,
banks, insurers, NGOs, distributors. Bloodykheeng's view: a single solution that serves every client's needs is very
hard; better a mockup to pitch, then requirements per client and a customised build on the Letshego architecture,
delivered in about a month. This note records the reasoning and what we settled.

## 1. What the market does

- Field sales products that sell across industries still **split by industry** and set each client up with
  configurable workflows: BeatRoute sells separately to African FMCG and to non-bank lenders, with workflows per market
  type and offline work as a core requirement ([BeatRoute Africa](https://beatroute.io/africa/field-management-system/),
  [BeatRoute for lenders](https://beatroute.io/africa/nbfc/)); FieldEZ pitches a banking edition with loan and card
  leads and collections ([FieldEZ BFSI deck](https://fr.slideshare.net/SarojKumarSharma1/fieldezcorporatepresentationbfsi-ver10)).
- Writing on industry-specific software says the same thing from the other side: one horizontal product needs endless
  customisation to fit each industry's workflow, which eats the margin; the fix is a set of prepared configurations, not
  bespoke work per client ([DevSquad](https://devsquad.com/blog/vertical-versus-horizontal-saas),
  [Ramotion](https://www.ramotion.com/blog/what-is-vertical-saas/)).
- These sources are vendor pages and opinion pieces: direction, not measurement.

## 2. What Letshego taught us

- Most of the work in Letshego is **not lending**: sign-in with an emailed code, users and roles, scoping by place
  (branch > territory > route), the offline field app with its first download and sync, targets and journey plans,
  geofenced visits with refusals recorded, notifications and live updates, maps, reports where every figure opens its
  list, exports, the audit trail, the History timeline, app lock, encrypted phone database, release key, load tests.
- The lending part (lead, KYC, loan application, maker-checker approvals, disbursement) is real but is the smaller part.
- Every client still changed things after seeing it (Letshego's 26 Nov meeting: 60+ requests, fields made optional,
  statuses renamed, approval limits per branch). A client always tailors; the question is how much is ready before.

## 3. What we settled

**Sell one product; deliver a configured core, an industry pack and the client's tailoring.**

| Layer | Share of the work | What it holds | Where it comes from |
| --- | --- | --- | --- |
| Core | about 80% | Everything in §2 except lending | Letshego, built and tested |
| Industry pack | about 15% | Lending: leads, KYC, applications, approvals. Distribution: outlets, orders, stock, collections. NGO: beneficiaries, visit and survey forms | Lending from Letshego; the others built once, then reused |
| Client tailoring | about 5% | Their words for things, their fields and stages, approval rules, branding, reports | Collected at requirements, built as real tables and columns (no "custom field" JSON) |

- **Pitch** with a prototype that has an **industry switch** (the same app and dashboard read "Leads, KYC, Loan" for a
  lender, "Outlets, Orders, Delivered" for a distributor, "Households, Survey, Enrolled" for an NGO) and a live demo on
  the client's own phones before they sign (1 Dec 2026: this replaced the two-week proof of concept).
- **Deliver** a client in an existing pack in about a month (week one learning their process, then fitting, testing and training); a new pack takes
  longer the first time, then it is ready for the next client.
- **Build** by copying the Letshego base into a SalesCore base the way Letshego came from GiftNest: brand, terms and
  modules switchable. One deployment per client at first.
- **Price** as the deck proposes: per active user per month (USD 5 to 20 by band), plus a setup fee per client for the
  tailoring and integrations.

## 4. Rejected

- **One package that fits everyone out of the box.** Each sector's workflow differs too much (a loan application is
  not an order), and Letshego showed that even one client reshapes the details. It would end in a slow, generic product.
- **A fresh build per client.** Throws away the 80% that is the same, makes every delivery slow and every client a
  separate code base to maintain.
- **A form builder for any sector** as the base. Generic forms store data no report can count reliably; Letshego's rule
  is real tables and columns. A survey form module can come with the NGO pack, where forms are the product.

## 5. Next

1. The prototype: rebranded (done 1 Dec), then the industry switch with distribution and NGO versions of the key screens.
2. A new deck built from the prototype's screens, claims kept to what we have plus "on request" items.
3. With Eisah: the first prospect to pitch. (Settled 1 Dec: SalesCore is Nexa AI's product; New Wave builds it behind the scenes.)
