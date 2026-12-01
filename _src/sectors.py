"""The industry switch: the same SalesCore core shown for other sectors than lending.

Lending is the full worked example (web.py, web2.py, mobile.py: the Letshego flow). Each sector here gets the four
screens that tell its story: the manager's overview (web), the field person's home, one record (an outlet, a household)
and the capture form (an order, a survey). Screen keys start with the sector's letter: d.. Distribution, n.. NGO; the
viewer's Sector selector shows one sector at a time (build.py).

Everything is drawn from one description per sector (SECTORS), so adding a sector is mostly words and numbers.
Sample data only: no real people, companies or figures (docs/decisions.md).
"""
from __future__ import annotations

from charts import funnel
from kit import (AMBER, BLUE, BRAND, BRAND_D, CARD, FAINT, GREEN, GREEN_D, INK, INK2, LINE, MUTED, RED, SVG, TEAL,
                 VIOLET, YELLOW, YELLOW_D, avatar, button, checkbox, chip, progress, radio, tint, tw)
from mobile import MH, MW, PAD, app_bar, bottom_nav, footer, hero_card, home_top, NAV_ITEMS, phone, stat_cards
from web import X0, X1, Y0, kpi, page_head, shell

# ------------------------------------------------------------------ the sectors
SECTORS = {
    "d": dict(
        name="Distribution",
        org="Demo Distributors Ltd",
        manager=("Grace Atim", "Sales Manager", "GA"),
        field_role="Sales rep", field_roles="Sales reps · merchandisers",
        rep=("David Okello", "DO"),
        search="Search outlets, orders, reps…",
        nav=[("SALES", [("Overview", "grid")]),
             ("PLANNING", [("Visit targets", "target"), ("Route plans", "route")]),
             ("FIELD", [("Sales reps", "users"), ("Field map", "map"), ("Outlets", "store")]),
             ("ORDERS", [("Orders", "listcheck"), ("Stock checks", "layers")]),
             ("ADMIN", [("Locations", "layers"), ("Users", "user"), ("Reports & audit", "history")])],
        badges={"Orders": ("23", YELLOW)},
        page=("Sales overview", "All 9 depots · 46 sales reps · Q3 2026 (1 Jul to 30 Sep) · sample data"),
        kpis=[("store", VIOLET, "Outlets visited", "18,940", "of 21,300 planned visits · 89%", 0.89, None, None),
              ("listcheck", TEAL, "Orders taken", "7,412", "39% of visits ended in an order", None, None, None),
              ("coins", GREEN, "Order value", "UGX 2.8B", "average UGX 378,000 an order", None, None, "+14% vs Q2"),
              ("check", GREEN_D, "Delivered", "6,955", "94% of orders delivered in 48 h", None, None, None),
              ("route", AMBER, "Route coverage", "87%", "outlets visited as planned", 0.87, None, None),
              ("users", RED, "Active reps", "44 / 46", "2 silent: no visit in 7+ days", 44 / 46, None, None)],
        funnel_title="Outlet to delivery", funnel_sub="Q3 2026 · all depots · visits that became delivered orders",
        funnel=[("Outlets visited", 18940, VIOLET), ("Ordered", 7412, TEAL), ("Delivered", 6955, GREEN)],
        funnel_of="of visits",
        table_title="Sales reps, best and weakest", table_sub="Q3 2026 · visits, orders and value",
        table_cols=[("SALES REP", 230, "start"), ("VISITS", 110, "end"), ("ORDERS", 110, "end"),
                    ("VALUE (UGX)", 140, "end"), ("STRIKE RATE", 120, "end")],
        table_rows=[("Brenda Akello", "BA", "Ntinda depot", "612", "301", "118.4M", "49%"),
                    ("Moses Kato", "MK", "Nakawa depot", "588", "276", "102.7M", "47%"),
                    ("David Okello", "DO", "Kireka depot", "540", "233", "91.2M", "43%"),
                    ("Esther Nabirye", "EN", "Mukono depot", "301", "71", "22.6M", "24%"),
                    ("Joseph Wasswa", "JW", "Wakiso depot", "188", "29", "8.9M", "15%")],
        side_title="Needs attention", side_sub="Flagged every morning from the visits and orders",
        side_rows=[("Kireka market route", "12 outlets not visited in 14 days", "Overdue"),
                   ("Joseph Wasswa", "No visit for 8 days", "Silent"),
                   ("Soda 500 ml", "Out of stock at 31 outlets", "At risk"),
                   ("Mukono depot", "Strike rate 24%, target 40%", "Behind")],
        hero=("TODAY'S ROUTE", "9", "/14", "outlets · 5 to go", 9 / 14, "Kireka market route", "6 orders",
              [(13, "Mon"), (12, "Tue"), (9, "Wed")], "Visits / day", "target 14 a day"),
        stats=[("Visits", "34", "this week", MUTED, VIOLET), ("Orders", "15", "UGX 5.7M", GREEN_D, TEAL),
               ("Stock", "3", "low-stock flags", MUTED, AMBER)],
        next_title="Next outlet", next_name="Mama Rose Shop", next_sub="Kireka market · 0.4 km · last order 9 days ago",
        actions=[("New order", "plus", "d04"), ("Stock check", "layers", None)],
        list_title="Today's outlets", list_rows=[("Kato Supermarket", "Ordered · UGX 640,000", "Visited"),
                                                 ("Mama Rose Shop", "Next · 0.4 km", "Due today"),
                                                 ("Nsimbi Wholesale", "Planned · 1.1 km", "Planned")],
        nav_role="rep", tabs=[("Home", "home", "d02"), ("Outlets", "store", "d03"), ("Orders", "listcheck", "d04"),
                              ("Me", "user", None)],
        record=dict(title="Mama Rose Shop", sub="Outlet · Kireka market route", ini="MR", color=TEAL,
                    chip=("Visited", GREEN), facts=[("Owner", "Rose Namubiru"), ("Phone", "0772 41··· ··"),
                                                     ("Type", "Retail shop · Kireka market"),
                                                     ("Location", "GPS verified · 6 m at check-in")],
                    sec_title="Last orders", rows=[("Order 18 Sep", "12 items · UGX 412,000", "Completed"),
                                                   ("Order 4 Sep", "9 items · UGX 298,500", "Completed"),
                                                   ("Order 21 Aug", "7 items · UGX 240,000", "Completed")],
                    extra_title="On the shelf today", extra=[("Soda 500 ml", 0.1, RED, "Low: 2 crates"),
                                                            ("Water 1 l", 0.7, GREEN, "7 crates"),
                                                            ("Juice 300 ml", 0.45, AMBER, "4 crates")],
                    primary=("New order", "d04")),
        form=dict(title="New order", sub="Mama Rose Shop · checked in 6 m away", lines=[
            ("Soda 500 ml (crate of 24)", "UGX 21,600", 6), ("Water 1 l (crate of 12)", "UGX 14,400", 4),
            ("Juice 300 ml (crate of 24)", "UGX 19,200", 2), ("Energy drink 250 ml (tray)", "UGX 31,000", 0)],
                  total=("Total", "UGX 225,600"), note="Delivery: tomorrow, Kireka van",
                  primary="Submit order"),
    ),
    "n": dict(
        name="NGO",
        org="Demo Community Programme",
        manager=("Ruth Achieng", "Programme Manager", "RA"),
        field_role="Field officer", field_roles="Field officers · enumerators",
        rep=("Grace Nakato", "GN"),
        search="Search households, officers…",
        nav=[("PROGRAMME", [("Overview", "grid")]),
             ("PLANNING", [("Visit targets", "target"), ("Visit plans", "route")]),
             ("FIELD", [("Field officers", "users"), ("Field map", "map"), ("Households", "home")]),
             ("DATA", [("Surveys", "listcheck"), ("Donor reports", "file")]),
             ("ADMIN", [("Locations", "layers"), ("Users", "user"), ("Reports & audit", "history")])],
        badges={"Surveys": ("8", YELLOW)},
        page=("Programme overview", "4 districts · 38 field officers · Q3 2026 (1 Jul to 30 Sep) · sample data"),
        kpis=[("home", VIOLET, "Households registered", "6,420", "of 7,000 targeted · 92%", 0.92, None, None),
              ("listcheck", TEAL, "Surveys completed", "5,180", "81% of registered households", None, None, None),
              ("usercheck", GREEN, "Enrolled", "3,960", "in the programme · 62%", None, None, "+9% vs Q2"),
              ("calendar", AMBER, "Follow-ups due", "214", "this week · 37 overdue", None, None, None),
              ("pin", GREEN_D, "Geo-verified visits", "97%", "within 50 m of the household", 0.97, None, None),
              ("users", RED, "Active officers", "36 / 38", "2 silent: no visit in 7+ days", 36 / 38, None, None)],
        funnel_title="Household journey", funnel_sub="Q3 2026 · all districts · registered to followed up",
        funnel=[("Registered", 6420, VIOLET), ("Surveyed", 5180, TEAL), ("Enrolled", 3960, GREEN)],
        funnel_of="of registered",
        table_title="Field officers, best and weakest", table_sub="Q3 2026 · visits, surveys and enrolments",
        table_cols=[("FIELD OFFICER", 230, "start"), ("VISITS", 110, "end"), ("SURVEYS", 110, "end"),
                    ("ENROLLED", 140, "end"), ("VERIFIED", 120, "end")],
        table_rows=[("Grace Nakato", "GN", "Mityana", "402", "361", "288", "99%"),
                    ("Peter Ochieng", "PO", "Mubende", "388", "340", "251", "98%"),
                    ("Sarah Auma", "SA", "Kassanda", "351", "297", "214", "97%"),
                    ("Isaac Mugisha", "IM", "Mityana", "190", "121", "70", "91%"),
                    ("Annet Kyomuhendo", "AK", "Mubende", "142", "88", "41", "84%")],
        side_title="Needs attention", side_sub="Flagged every morning from the visits and surveys",
        side_rows=[("Kassanda parish 3", "37 follow-ups overdue", "Overdue"),
                   ("Annet Kyomuhendo", "No visit for 9 days", "Silent"),
                   ("Survey photos", "6 without a household photo", "At risk"),
                   ("Donor report Q3", "Ready to export: 4 districts", "Completed")],
        hero=("TODAY'S VISITS", "6", "/10", "households · 4 to go", 0.6, "Mityana parish 2", "5 surveys",
              [(9, "Mon"), (11, "Tue"), (6, "Wed")], "Visits / day", "target 10 a day"),
        stats=[("Visits", "26", "this week", MUTED, VIOLET), ("Surveys", "21", "completed", GREEN_D, TEAL),
               ("Follow-ups", "4", "due today", MUTED, AMBER)],
        next_title="Next household", next_name="Namusoke household", next_sub="Mityana parish 2 · 0.7 km · follow-up due",
        actions=[("New survey", "plus", "n04"), ("Register", "userplus", None)],
        list_title="Today's households", list_rows=[("Kizza household", "Surveyed · enrolled", "Visited"),
                                                    ("Namusoke household", "Next · follow-up · 0.7 km", "Due today"),
                                                    ("Ssali household", "Planned · new · 1.3 km", "Planned")],
        nav_role="ngo", tabs=[("Home", "home", "n02"), ("Households", "home", "n03"), ("Surveys", "listcheck", "n04"),
                              ("Me", "user", None)],
        record=dict(title="Namusoke household", sub="Household · Mityana parish 2", ini="NH", color=VIOLET,
                    chip=("Enrolled", GREEN), facts=[("Head of household", "Jane Namusoke"),
                                                     ("Members", "6 · 4 children under 15"),
                                                     ("Programme", "Nutrition support · since Jul"),
                                                     ("Location", "GPS verified · 11 m at check-in")],
                    sec_title="Visits", rows=[("Follow-up 22 Sep", "Survey 3 of 4 · photos 2", "Completed"),
                                              ("Follow-up 1 Sep", "Survey 2 of 4 · photos 2", "Completed"),
                                              ("Registration 12 Jul", "Baseline survey · consent signed", "Completed")],
                    extra_title="Programme progress", extra=[("Surveys done", 0.75, TEAL, "3 of 4"),
                                                            ("Visits on time", 0.9, GREEN, "9 of 10"),
                                                            ("Children weighed", 0.5, AMBER, "2 of 4")],
                    primary=("Start follow-up survey", "n04")),
        form=dict(title="Follow-up survey", sub="Namusoke household · checked in 11 m away", questions=[
            ("Meals eaten yesterday by the children", ["1", "2", "3 or more"], 2),
            ("Anyone sick in the last two weeks?", ["No", "Yes, treated", "Yes, not treated"], 0),
            ("Received this month's support pack?", ["Yes", "No"], 0)],
                  photo="Photo of the support pack", consent="Household head agreed to this visit",
                  primary="Submit survey"),
    ),
}

STATUS_COLOR = {"Visited": GREEN, "Due today": AMBER, "Planned": MUTED, "Completed": TEAL, "Overdue": RED,
                "Silent": RED, "At risk": AMBER, "Behind": RED}


def _chip_status(s, x, y, label, anchor_end=True):
    col = STATUS_COLOR.get(label, BLUE)
    w = tw(label, 11.5, 600) + 24
    x0 = x - w if anchor_end else x
    chip(s, x0, y, label, col, h=22, size=11.5, dot=True)
    return w


# ------------------------------------------------------------------ web: the manager's overview
def overview(k):
    c = SECTORS[k]
    targets = {"Overview": f"{k}01"}
    s = shell(f"{k.upper()}1 {c['name']}: overview", "Overview", [c["name"], "Overview"], user=c["manager"],
              nav=c["nav"], nav_target=targets, badges=c["badges"], search=c["search"], app_who=c["field_roles"],
              app_link=f"{k}02", home_target=f"{k}01")
    page_head(s, *c["page"])
    with s.g("sector note"):
        label = f"Sector: {c['name']} · {c['org']}"
        w = tw(label, 12.5, 600) + 44
        s.rect(X1 - w, Y0 + 10, w, 32, fill=tint(TEAL, 0.1), rx=16, name="sector pill")
        s.icon("layers", X1 - w + 14, Y0 + 17, 16, TEAL, 2)
        s.text(X1 - w + 36, Y0 + 31, label, 12.5, 600, TEAL)
    # KPI row
    n = len(c["kpis"])
    gap = 16
    kw = (X1 - X0 - gap * (n - 1)) / n
    y = Y0 + 84
    for i, (ic, col, lab, val, sub, frac, tag, delta) in enumerate(c["kpis"]):
        kpi(s, X0 + i * (kw + gap), y, kw, 150, ic, col, lab, val, sub, frac=frac, tag=tag, delta=delta)
    # funnel + attention
    y += 150 + 20
    fw = (X1 - X0) * 0.58
    s.rect(X0, y, fw, 300, fill=CARD, rx=12, stroke=LINE, name="funnel card")
    s.text(X0 + 24, y + 38, c["funnel_title"], 17, 600, INK)
    s.text(X0 + 24, y + 60, c["funnel_sub"], 13, 400, MUTED)
    funnel(s, X0 + 24, y + 92, fw - 48, c["funnel"], row_h=48, gap=16, label_w=170, of=c["funnel_of"])
    ax = X0 + fw + 20
    aw = X1 - ax
    s.rect(ax, y, aw, 300, fill=CARD, rx=12, stroke=LINE, name="attention card")
    s.text(ax + 24, y + 38, c["side_title"], 17, 600, INK)
    s.text(ax + 24, y + 60, c["side_sub"], 13, 400, MUTED, maxw=aw - 48)
    for i, (t, sub, st) in enumerate(c["side_rows"]):
        ry = y + 86 + i * 52
        if i:
            s.line(ax + 24, ry - 8, ax + aw - 24, ry - 8, LINE)
        s.text(ax + 24, ry + 14, t, 14, 600, INK, maxw=aw - 200)
        s.text(ax + 24, ry + 33, sub, 12.5, 400, MUTED, maxw=aw - 200)
        _chip_status(s, ax + aw - 24, ry + 6, st)
    # table
    y += 300 + 20
    th = 1080 - 24 - y
    s.rect(X0, y, X1 - X0, th, fill=CARD, rx=12, stroke=LINE, name="table card")
    s.text(X0 + 24, y + 38, c["table_title"], 17, 600, INK)
    s.text(X0 + 24, y + 60, c["table_sub"], 13, 400, MUTED)
    cols = c["table_cols"]
    tot = sum(w for _, w, _ in cols)
    scale = (X1 - X0 - 48) / tot
    hy = y + 78
    s.rect(X0 + 1, hy, X1 - X0 - 2, 34, fill="#F7F8FB", name="table head")
    cx = X0 + 24
    for lab, w, al in cols:
        w *= scale
        s.text(cx + (w - 16 if al == "end" else 0), hy + 22, lab, 11, 600, MUTED, anchor="end" if al == "end" else "start",
               spacing=0.6)
        cx += w
    rh = (th - 78 - 34 - 10) / len(c["table_rows"])
    for i, (nm, ini, sub, *vals) in enumerate(c["table_rows"]):
        ry = hy + 34 + i * rh
        cx = X0 + 24
        avatar(s, cx + 16, ry + rh / 2, 15, ini, [GREEN, TEAL, BLUE, AMBER, RED][i])
        s.text(cx + 42, ry + rh / 2 - 2, nm, 13.5, 600, INK)
        s.text(cx + 42, ry + rh / 2 + 15, sub, 11.5, 400, MUTED)
        cx += cols[0][1] * scale
        for j, v in enumerate(vals):
            w = cols[j + 1][1] * scale
            last = j == len(vals) - 1
            col = (GREEN if i < 3 else RED) if last else INK
            s.text(cx + w - 16, ry + rh / 2 + 5, v, 13.5, 700 if last else 400, col, anchor="end")
            cx += w
    return s


# ------------------------------------------------------------------ phone: the field person's home
def home(k):
    c = SECTORS[k]
    NAV_ITEMS[c["nav_role"]] = c["tabs"]
    s = phone(f"{k.upper()}2 {c['name']}: home ({c['field_role'].lower()})")
    home_top(s, c["rep"][1], c["rep"][0])
    hero_card(s, 108, *c["hero"])
    s.text(PAD, 300, "This week", 15, 700, INK)
    stat_cards(s, 312, c["stats"])
    with s.g("next"):
        y = 418
        s.text(PAD, y, c["next_title"], 15, 700, INK)
        y += 12
        s.rect(PAD, y, MW - 2 * PAD, 112, fill=CARD, rx=20, stroke=LINE)
        s.rect(PAD + 14, y + 14, 36, 36, fill=tint(BRAND, 0.1), rx=11)
        s.icon("store" if k == "d" else "home", PAD + 22, y + 22, 20, BRAND, 2)
        s.text(PAD + 62, y + 30, c["next_name"], 14, 700, INK)
        s.text(PAD + 62, y + 48, c["next_sub"], 11.5, 400, GREEN_D, maxw=MW - 2 * PAD - 80)
        s.link(PAD, y, MW - 2 * PAD, 60, f"{k}03")
        bw = (MW - 2 * PAD - 38) / 2
        for i, (lab, ic, tgt) in enumerate(c["actions"]):
            x = PAD + 14 + i * (bw + 10)
            button(s, x, y + 64, lab, "primary" if i == 0 else "soft", icon=ic, w=bw, h=36, size=13)
            if tgt:
                s.link(x, y + 64, bw, 36, tgt)
    with s.g("today"):
        y = 566
        s.text(PAD, y, c["list_title"], 15, 700, INK)
        y += 12
        s.rect(PAD, y, MW - 2 * PAD, 3 * 42 + 8, fill=CARD, rx=18, stroke=LINE)
        for i, (t, sub, st) in enumerate(c["list_rows"]):
            ry = y + 4 + i * 42
            if i:
                s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
            s.text(PAD + 14, ry + 18, t, 13, 600, INK, maxw=170)
            s.text(PAD + 14, ry + 35, sub, 11, 400, MUTED, maxw=180)
            _chip_status(s, MW - PAD - 12, ry + 11, st)
            s.link(PAD, ry, MW - 2 * PAD, 42, f"{k}03")
    bottom_nav(s, "Home", role=c["nav_role"])
    return s


# ------------------------------------------------------------------ phone: one record
def record(k):
    c = SECTORS[k]
    r = c["record"]
    NAV_ITEMS[c["nav_role"]] = c["tabs"]
    s = phone(f"{k.upper()}3 {c['name']}: {r['title']}")
    app_bar(s, r["title"], back=f"{k}02", sub=r["sub"], right="more", history=True)
    with s.g("head"):
        y = 96
        avatar(s, PAD + 26, y + 26, 26, r["ini"], r["color"])
        s.text(PAD + 64, y + 22, r["title"], 16, 700, INK, maxw=MW - 2 * PAD - 150)
        lab, col = r["chip"]
        chip(s, PAD + 64, y + 32, lab, col, h=22, size=11.5, dot=True)
        s.rect(MW - PAD - 92, y + 6, 92, 40, fill=tint(GREEN, 0.12), rx=12)
        s.icon("pin", MW - PAD - 84, y + 16, 18, GREEN_D, 2)
        s.text(MW - PAD - 62, y + 31, "Check in", 12.5, 700, GREEN_D)
    with s.g("facts"):
        y = 170
        s.rect(PAD, y, MW - 2 * PAD, 4 * 40 + 8, fill=CARD, rx=18, stroke=LINE)
        for i, (lab, val) in enumerate(r["facts"]):
            ry = y + 4 + i * 40
            if i:
                s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
            s.text(PAD + 14, ry + 25, lab, 12, 400, MUTED)
            s.text(MW - PAD - 14, ry + 25, val, 12.5, 600, INK, anchor="end", maxw=200)
    with s.g("rows"):
        y = 356
        s.text(PAD, y, r["sec_title"], 15, 700, INK)
        y += 12
        s.rect(PAD, y, MW - 2 * PAD, 3 * 46 + 8, fill=CARD, rx=18, stroke=LINE)
        for i, (t, sub, st) in enumerate(r["rows"]):
            ry = y + 4 + i * 46
            if i:
                s.line(PAD + 14, ry, MW - PAD - 14, ry, LINE)
            s.text(PAD + 14, ry + 20, t, 13, 600, INK, maxw=180)
            s.text(PAD + 14, ry + 37, sub, 11, 400, MUTED, maxw=200)
            _chip_status(s, MW - PAD - 12, ry + 13, st)
    with s.g("extra"):
        y = 538
        s.text(PAD, y, r["extra_title"], 15, 700, INK)
        y += 12
        s.rect(PAD, y, MW - 2 * PAD, 3 * 40 + 12, fill=CARD, rx=18, stroke=LINE)
        for i, (lab, frac, col, note) in enumerate(r["extra"]):
            ry = y + 10 + i * 40
            s.text(PAD + 14, ry + 14, lab, 12.5, 600, INK, maxw=170)
            s.text(MW - PAD - 14, ry + 14, note, 11.5, 600, col, anchor="end")
            progress(s, PAD + 14, ry + 22, MW - 2 * PAD - 28, frac, col, h=6)
    footer(s, r["primary"][0], r["primary"][1], icon="plus")
    return s


# ------------------------------------------------------------------ phone: the capture form
def form(k):
    c = SECTORS[k]
    f = c["form"]
    s = phone(f"{k.upper()}4 {c['name']}: {f['title'].lower()}")
    app_bar(s, f["title"], back=f"{k}03", sub=f["sub"], history=True)
    with s.g("verified"):
        y = 92
        s.rect(PAD, y, MW - 2 * PAD, 40, fill=tint(GREEN, 0.12), rx=12)
        s.icon("check", PAD + 12, y + 10, 20, GREEN_D, 2.4)
        s.text(PAD + 40, y + 25, "Visit verified by GPS · saved on the phone", 12.5, 600, GREEN_D,
               maxw=MW - 2 * PAD - 52)
    y = 150
    if k == "d":
        s.text(PAD, y, "Products", 15, 700, INK)
        y += 12
        for name, price, qty in f["lines"]:
            s.rect(PAD, y, MW - 2 * PAD, 60, fill=CARD, rx=14, stroke=LINE)
            s.text(PAD + 14, y + 25, name, 13, 600, INK, maxw=190)
            s.text(PAD + 14, y + 44, price, 11.5, 400, MUTED)
            bx = MW - PAD - 112
            s.rect(bx, y + 14, 100, 32, fill=tint(BRAND, 0.06), rx=10, stroke=LINE)
            s.text(bx + 18, y + 35, "−", 16, 700, INK2, anchor="middle")
            s.text(bx + 50, y + 35, str(qty), 14, 700, INK if qty else FAINT, anchor="middle")
            s.text(bx + 82, y + 35, "+", 16, 700, BRAND, anchor="middle")
            y += 68
        y += 4
        s.rect(PAD, y, MW - 2 * PAD, 76, fill=CARD, rx=14, stroke=LINE)
        s.text(PAD + 14, y + 28, f["total"][0], 13, 600, MUTED)
        s.text(MW - PAD - 14, y + 30, f["total"][1], 19, 700, INK, anchor="end")
        s.icon("route", PAD + 14, y + 44, 16, TEAL, 2)
        s.text(PAD + 36, y + 57, f["note"], 12, 600, TEAL, maxw=MW - 2 * PAD - 50)
    else:
        for q, opts, on in f["questions"]:
            s.text(PAD, y, q, 13.5, 700, INK, maxw=MW - 2 * PAD)
            y += 12
            for i, o in enumerate(opts):
                s.rect(PAD, y, MW - 2 * PAD, 36, fill=CARD, rx=10, stroke=BRAND if i == on else LINE)
                radio(s, PAD + 20, y + 18, on=i == on)
                s.text(PAD + 38, y + 23, o, 13, 600 if i == on else 400, INK)
                y += 42
            y += 16
        s.rect(PAD, y, MW - 2 * PAD, 52, fill=CARD, rx=12, stroke=LINE, dash="5 4")
        s.icon("camera", PAD + 14, y + 16, 20, BRAND, 2)
        s.text(PAD + 44, y + 31, f["photo"], 13, 600, BRAND, maxw=MW - 2 * PAD - 60)
        y += 64
        checkbox(s, PAD + 2, y, checked=True)
        s.text(PAD + 30, y + 14, f["consent"], 12.5, 400, INK2, maxw=MW - 2 * PAD - 34)
    footer(s, f["primary"], f"{k}02", icon="send", secondary="Draft", sec_target=f"{k}03")
    return s


# ------------------------------------------------------------------ the screen functions
def d01_overview():
    return overview("d")


def d02_home():
    return home("d")


def d03_record():
    return record("d")


def d04_form():
    return form("d")


def n01_overview():
    return overview("n")


def n02_home():
    return home("n")


def n03_record():
    return record("n")


def n04_form():
    return form("n")


WEB_SCREENS = [d01_overview, n01_overview]
MOBILE_SCREENS = [d02_home, d03_record, d04_form, n02_home, n03_record, n04_form]
SCREENS = WEB_SCREENS + MOBILE_SCREENS
