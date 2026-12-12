"""Bright, explanatory charts for the article. HTML/SVG only (no generated imagery).
Reads output/results.json for the simulation charts. Render to PNG with ./render.sh (needs shot-scraper)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
R = json.loads((ROOT / "output" / "results.json").read_text())
A = json.loads((ROOT / "sim" / "assumptions.json").read_text())
OUT = ROOT / "charts"
OUT.mkdir(exist_ok=True)

BG, SOFT, INK, MUTED, LINE = "#FFFFFF", "#F4F7FB", "#0F172A", "#5B6B82", "#E2E8F0"
TEAL, AMBER, CORAL, INDIGO, GREEN, SKY = "#0EA5A4", "#F59E0B", "#EF4444", "#4F46E5", "#16A34A", "#0284C7"
COPY = "© 2026 trykarkedekho.com. All rights reserved."
SYN = f"SYNTHETIC DATA · fictional retailer · illustrative only · github.com/RajaMDM/agentic-commerce-sim · {COPY}"


def page(name, body, h=675, foot=COPY, badge=None):
    b = f'<div style="position:absolute;top:30px;right:44px;background:{AMBER};color:#fff;font-weight:800;font-size:14px;letter-spacing:1.5px;padding:8px 14px;border-radius:8px">{badge}</div>' if badge else ""
    (OUT / f"{name}.html").write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Calibri;src:url(fonts/Calibri.ttf)}}@font-face{{font-family:Calibri;font-weight:700 900;src:url(fonts/Calibrib.ttf)}}@font-face{{font-family:Calibri;font-style:italic;src:url(fonts/Calibrii.ttf)}}@font-face{{font-family:Calibri;font-weight:700 900;font-style:italic;src:url(fonts/Calibriz.ttf)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:{h}px;background:{BG};color:{INK};font-family:Calibri,sans-serif;padding:40px 52px;position:relative;overflow:hidden}}
.k{{color:{TEAL};font-size:14px;letter-spacing:2px;text-transform:uppercase;font-weight:800}}
h1{{font-size:36px;line-height:1.15;margin:8px 0 6px;font-weight:800;max-width:1000px}}
.sub{{color:{MUTED};font-size:17px}}
.foot{{position:absolute;bottom:16px;left:52px;right:52px;color:{MUTED};font-size:12px;border-top:1px solid {LINE};padding-top:8px}}
.card{{background:{SOFT};border-radius:14px;padding:18px 20px}}
.pill{{display:inline-block;padding:5px 11px;border-radius:999px;font-size:13px;font-weight:700;margin:3px 4px 3px 0}}
</style></head><body>{b}{body}<div class="foot">{foot}</div></body></html>""")


# ---------- Cover: the one-line instruction that changes retail ----------
page("cover", f"""
<div style="display:flex;gap:40px;align-items:center;height:560px">
 <div style="flex:1.15">
  <div class="k">Agentic commerce · Gulf retail · December 2026</div>
  <div style="font-size:66px;font-weight:900;line-height:1.02;margin-top:16px">Your next customer is <span style="color:{TEAL}">software</span>.</div>
  <div style="font-size:22px;color:{MUTED};margin-top:22px;line-height:1.4">Muse, Claude Duet and the new wave of AI agents. What is real, what is hype, and what retailers should do next.</div>
  <div style="margin-top:26px"><span class="pill" style="background:#FEE2E2;color:{CORAL}">Block it</span><span class="pill" style="background:#FEF3C7;color:#B45309">Let it in</span><span class="pill" style="background:#CCFBF1;color:#0F766E">Own the door</span></div>
 </div>
 <div style="flex:0.85;display:flex;justify-content:center">
  <div style="width:330px;height:540px;border-radius:44px;background:{INK};padding:14px;box-shadow:0 20px 50px rgba(15,23,42,.25)">
   <div style="width:100%;height:100%;border-radius:32px;background:#EAF7F1;padding:22px 16px;font-size:15px;line-height:1.35">
    <div style="text-align:center;color:{MUTED};font-size:12px;margin-bottom:14px">Illustration · not a real conversation</div>
    <div style="background:#D9FDD3;border-radius:14px 14px 4px 14px;padding:11px 13px;margin-left:40px">Reorder my usual groceries. Under Dh200. Ask me before checkout.</div>
    <div style="background:#fff;border-radius:14px 14px 14px 4px;padding:11px 13px;margin:12px 34px 0 0">Basket ready. 23 items from your usual store. <b>Dh184</b>. Two swaps because of stock. Approve?</div>
    <div style="display:flex;gap:8px;margin:12px 34px 0 0"><div style="flex:1;text-align:center;background:{TEAL};color:#fff;border-radius:10px;padding:9px;font-weight:700">Approve</div><div style="flex:1;text-align:center;background:#fff;border-radius:10px;padding:9px;font-weight:700;color:{MUTED}">Show swaps</div></div>
    <div style="margin-top:22px;background:#fff;border:2px dashed {AMBER};border-radius:12px;padding:11px 12px;font-size:13px;color:#92400E">The shopper never opened your app. No banner. No cross-sell. Points? Only if the agent knows who they are.</div>
   </div>
  </div>
 </div>
</div>""", 630)

# ---------- 01 The visit that disappears ----------
def lane(steps, color):
    out = ""
    for i, (t, sub, on) in enumerate(steps):
        bg = "#fff" if on else "#F1F5F9"
        bd = color if on else "#CBD5E1"
        tc = INK if on else "#94A3B8"
        deco = "" if on else "text-decoration:line-through;"
        out += f'<div style="flex:1;background:{bg};border:2px solid {bd};border-radius:12px;padding:12px 10px;text-align:center"><div style="font-weight:800;font-size:17px;color:{tc};{deco}">{t}</div><div style="font-size:12.5px;color:{MUTED};margin-top:4px">{sub}</div></div>'
        if i < len(steps) - 1:
            out += f'<div style="align-self:center;color:{bd};font-size:24px;font-weight:900">›</div>'
    return f'<div style="display:flex;gap:8px">{out}</div>'

today = [("Opens your app", "you see who they are", True), ("Sees a banner", "retail media revenue", True), ("Adds the matching item", "cross-sell", True),
         ("Earns points", "loyalty profile grows", True), ("Checks out", "you learn for next time", True)]
agent = [("Asks the agent", "in WhatsApp", True), ("Banner", "agents do not browse", False), ("Cross-sell", "agent sticks to the list", False),
         ("Points", "guest checkout, no ID", False), ("Checks out", "cheapest match wins", True)]
page("01_visit_disappears", f"""
<div class="k">What changes</div>
<h1>A sale without a visit</h1>
<div class="sub">Same basket, two journeys. Grey steps are the ones an agent skips unless you build for it.</div>
<div style="margin-top:26px"><div style="font-weight:800;color:{TEAL};margin-bottom:8px">TODAY · the shopper visits</div>{lane(today, TEAL)}</div>
<div style="margin-top:26px"><div style="font-weight:800;color:{CORAL};margin-bottom:8px">WITH A PERSONAL AGENT · the agent visits for them</div>{lane(agent, CORAL)}</div>
<div class="card" style="margin-top:26px;font-size:18px;border-left:6px solid {AMBER}">"In agentic commerce, a retailer can make a sale and never receive a visit." <span style="color:{MUTED}">BCG, 2026</span></div>
""", 600, foot=f"Concept diagram based on BCG, How Retailers Can Win With AI Shopping Agents (2026) · {COPY}")

# ---------- 02 Real public numbers ----------
tiles = [
    ("50%", "of MENA consumers are ready for an AI assistant to shop for them", "Checkout.com, MENA Digital Commerce 2026", TEAL),
    ("55%", "of MENA consumers name privacy as the main barrier", "Checkout.com, MENA Digital Commerce 2026", CORAL),
    ("31%", "of Cyber Week shoppers tried a personal agent like Muse or Dots", "Salesforce, Cyber Week 2026 (global)", INDIGO),
    ("50%", "of agent-placed orders on Forter's network came from Muse (Dec 4-10)", "Forter network data, Dec 2026", SKY),
    ("+72%", "better conversion for AI-referred visits on US Cyber Monday", "Adobe, via Motion and Gain, Dec 2026", GREEN),
    ("6%", "of surveyed retailers block agents. 42% open their data to any agent", "BCG retailer survey, 2026", AMBER),
]
cells = "".join(f'<div class="card" style="border-top:5px solid {c}"><div style="font-size:48px;font-weight:900;color:{c};line-height:1">{n}</div><div style="font-size:16.5px;margin-top:10px;line-height:1.35;min-height:46px">{t}</div><div style="font-size:12px;color:{MUTED};margin-top:10px">{s}</div></div>' for n, t, s, c in tiles)
page("02_public_numbers", f"""
<div class="k">Published data, not modelled</div>
<h1>Shoppers are ready. Trust is the gate.</h1>
<div class="sub">What the first agentic shopping season actually measured.</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px">{cells}</div>
""", 640, foot=f"Sources as labelled. Salesforce 'AI-influenced' sales are modelled by the vendor. US and global figures are not GCC figures. · {COPY}")

# ---------- 03 MENA first movers ----------
muse_groups = [("Grocery", ["Carrefour", "LuLu Hypermarket", "Ninja"]), ("Marketplace", ["noon", "dubizzle", "Salla"]),
               ("Mobility", ["Careem"]), ("Property", ["Bayut"]), ("Fashion and beauty", ["Landmark Group", "FACES"]), ("Health", ["myAster"])]
mg = "".join(f'<div style="margin-bottom:9px"><div style="font-size:12px;color:{MUTED};text-transform:uppercase;letter-spacing:1px;font-weight:700">{g}</div>' + "".join(f'<span class="pill" style="background:#E0F2FE;color:#075985">{n}</span>' for n in ns) + "</div>" for g, ns in muse_groups)
page("03_mena_first_movers", f"""
<div class="k">Gulf · December 2026</div>
<h1>Who moved first, and how</h1>
<div class="sub">Three different bets by the region's early movers.</div>
<div style="display:flex;gap:18px;margin-top:22px">
 <div class="card" style="flex:1.25;border-top:5px solid {SKY}">
  <div style="font-size:20px;font-weight:800;color:{SKY}">1. Plug into Muse</div>
  <div style="font-size:14px;color:{MUTED};margin:4px 0 12px">11 regional launch partners. Shoppers link an account, or Muse navigates the site.</div>{mg}
 </div>
 <div class="card" style="flex:1;border-top:5px solid {TEAL}">
  <div style="font-size:20px;font-weight:800;color:{TEAL}">2. Build your own agent too</div>
  <div style="font-size:14px;color:{MUTED};margin:4px 0 12px">Keep the front door while joining Muse.</div>
  <div style="font-size:24px;font-weight:900">AskCareem</div>
  <div style="font-size:15px;line-height:1.5;margin-top:6px">Beta in Dubai and Amman, launched the day before Muse. Books rides, orders food and groceries using saved addresses and past orders. Confirms before it pays.</div>
  <div style="font-size:14px;color:{MUTED};margin-top:12px;font-style:italic">"An agent is only as useful as what it can get done in the real world."</div>
 </div>
 <div class="card" style="flex:1;border-top:5px solid {INDIGO}">
  <div style="font-size:20px;font-weight:800;color:{INDIGO}">3. Put Claude to work inside</div>
  <div style="font-size:14px;color:{MUTED};margin:4px 0 12px">Work agents for the people who run the business.</div>
  <div style="font-size:19px;font-weight:900">Emirates NBD</div>
  <div style="font-size:15px;line-height:1.45;margin-top:4px">Claude and Claude Code across its engineering lifecycle. Announced 11 Dec.</div>
  <div style="font-size:19px;font-weight:900;margin-top:14px">Salesforce in Saudi</div>
  <div style="font-size:15px;line-height:1.45;margin-top:4px">"Claudeforce" brings Claude into CRM data for sales and service teams.</div>
  <div style="font-size:13px;color:{MUTED};margin-top:12px">Claude Duet is live in the UAE. No MENA firm has announced a Duet rollout yet.</div>
 </div>
</div>""", 675, foot=f"Sources: Arab News, Gulf Business, Careem blog, WAM, Arabian Business, Dec 2026 · {COPY}")

# ---------- 04 Scenarios (synthetic) ----------
c = R["commerce"]
items = [("open_web", "B. Let agents in, do nothing else", AMBER), ("own_the_door", "C. Own the door (connector + loyalty ID)", TEAL)]
maxv = max(c[k]["delta_y2_p90"] for k, _, _ in items) * 1.12
W, H, x0, y0 = 1090, 360, 70, 320
scale = (H - 60) / maxv
svg = [f'<svg width="{W}" height="{H+30}" font-family="Calibri">']
for gv in range(0, int(maxv / 1e6) + 1, 10):
    y = y0 - gv * 1e6 * scale
    svg.append(f'<line x1="{x0}" x2="{W}" y1="{y}" y2="{y}" stroke="{LINE}"/><text x="{x0-10}" y="{y+5}" fill="{MUTED}" font-size="13" text-anchor="end">+{gv}M</text>')
svg.append(f'<line x1="{x0}" x2="{W}" y1="{y0}" y2="{y0}" stroke="{CORAL}" stroke-width="3" stroke-dasharray="8 6"/>')
svg.append(f'<text x="{W}" y="{y0+24}" fill="{CORAL}" font-size="14" font-weight="700" text-anchor="end">A. Block agents = zero line</text>')
for (gl, yk), gxx in zip([("Year 1", "y1"), ("Year 2", "y2")], [x0 + 90, x0 + 560]):
    svg.append(f'<text x="{gxx+170}" y="{y0+50}" fill="{INK}" font-size="19" font-weight="800" text-anchor="middle">{gl}</text>')
    for i, (k, _, col) in enumerate(items):
        v = c[k]; p50, p10, p90 = v[f"delta_{yk}_p50"], v[f"delta_{yk}_p10"], v[f"delta_{yk}_p90"]
        bx = gxx + i * 190; cx = bx + 75
        svg.append(f'<rect x="{bx}" y="{y0-p50*scale}" width="150" height="{p50*scale}" rx="8" fill="{col}"/>')
        svg.append(f'<line x1="{cx}" x2="{cx}" y1="{y0-p90*scale}" y2="{y0-p10*scale}" stroke="{INK}" stroke-width="2"/>')
        for yy in (p90, p10):
            svg.append(f'<line x1="{cx-12}" x2="{cx+12}" y1="{y0-yy*scale}" y2="{y0-yy*scale}" stroke="{INK}" stroke-width="2"/>')
        svg.append(f'<text x="{cx}" y="{y0-p90*scale-12}" fill="{INK}" font-size="17" font-weight="800" text-anchor="middle">+{p50/1e6:.0f}M</text>')
svg.append("</svg>")
legend = "".join(f'<span style="margin-right:28px"><span style="display:inline-block;width:14px;height:14px;background:{col};border-radius:3px;margin-right:8px;vertical-align:-2px"></span>{label}</span>' for _, label, col in items)
page("04_scenarios", f"""
<div class="k">Simulation · 2,000 runs · 24 months</div>
<h1>Year one rewards whoever opens the door. Year two rewards whoever owns it.</h1>
<div class="sub">Extra gross margin vs blocking agents, AED, for a fictional retailer. Bar = median, whisker = P10 to P90.</div>
<div style="margin-top:12px;font-size:15px">{legend}</div>
<div style="margin-top:4px">{''.join(svg)}</div>""", 680, foot=SYN, badge="SYNTHETIC DATA")

# ---------- 05 What each choice keeps (synthetic) ----------
sc = A["scenarios"]
rows = [("Shoppers you still recognise", lambda k: f"{c[k]['identity_capture']:.0%}"),
        ("Cross-sell on agent orders", lambda k: f"{sc[k]['attach_rate_agent']:.0%}"),
        ("Agent orders, 24 months", lambda k: f"{c[k]['agent_orders_24m_p50']/1e3:,.0f}k"),
        ("Fraud losses, 24 months", lambda k: f"AED {c[k]['fraud_24m_p50']/1e6:.1f}M"),
        ("Chance of a major incident, yr 1", lambda k: f"{A['security'][k]['p_major_incident_year']:.0%}")]
cols = [("block", "A. Block agents", CORAL), ("open_web", "B. Let agents in", AMBER), ("own_the_door", "C. Own the door", TEAL)]
cards = ""
for k, label, col in cols:
    lines = "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:11px 0;border-bottom:1px solid {LINE}"><span style="color:{MUTED};font-size:15px">{n}</span><span style="font-size:20px;font-weight:800">{f(k)}</span></div>' for n, f in rows)
    cards += f'<div class="card" style="flex:1;border-top:6px solid {col};background:#fff;border:1px solid {LINE}"><div style="color:{col};font-size:21px;font-weight:800;margin-bottom:6px">{label}</div>{lines}</div>'
page("05_keep_vs_lose", f"""
<div class="k">Simulation · what each choice keeps</div>
<h1>Orders are only half the story</h1>
<div class="sub">Medians across 2,000 runs for a fictional retailer. Every input is an editable assumption.</div>
<div style="display:flex;gap:20px;margin-top:24px">{cards}</div>""", 620, foot=SYN, badge="SYNTHETIC DATA")

# ---------- 06 Landscape ----------
ag = [("Meta Muse", "Shoppers", "WhatsApp, iOS, Android, web", "Free for most use, paid plans for heavier use", "Approval for every purchase. Never sees passwords or card details", "Live in six Gulf states with 11 local partners", SKY),
      ("OpenAI Dots", "Shoppers", "Inside ChatGPT", "ChatGPT Wallet pays with a token, not your card number", "Face ID or fingerprint before each purchase", "Not confirmed in the Gulf at time of writing", GREEN),
      ("Google Tasks", "Shoppers", "Inside Gemini", "Free in the US, Canada, Japan, Korea, Australia and India", "Pays with Google Pay. Can call businesses for you", "Gulf not in the free launch list", AMBER),
      ("Claude Duet", "Professionals and small business", "Own app on iOS, Android, Mac and web", "Pro, Max, Ultra and Team plans", "Checks before sending or buying. Never directly sees passwords", "Live in the UAE. Runs the head office, not the shelf", INDIGO)]
hdr = ["Built for", "Lives in", "Access", "Payments and safety", "Gulf status"]
cards = ""
for name, *vals, col in ag:
    lines = "".join(f'<div style="padding:7px 0;border-bottom:1px solid {LINE}"><div style="color:{MUTED};font-size:11.5px;text-transform:uppercase;letter-spacing:1px;font-weight:700">{h}</div><div style="font-size:15px;margin-top:2px">{v}</div></div>' for h, v in zip(hdr, vals))
    cards += f'<div class="card" style="flex:1;border-top:6px solid {col}"><div style="color:{col};font-size:21px;font-weight:900;margin-bottom:4px">{name}</div>{lines}</div>'
page("06_landscape", f"""
<div class="k">December 2026</div>
<h1>Four agents, two different jobs</h1>
<div class="sub">Shopper agents change how customers reach you. Work agents change how your teams run.</div>
<div style="display:flex;gap:14px;margin-top:20px">{cards}</div>""", 660, foot=f"Sources: Meta, OpenAI, Google, Anthropic announcements and press coverage, Sep to Dec 2026 · {COPY}")

# ---------- 07 Seven locks ----------
locks = [("Recognise good agents", "Bot rules that let verified agents in and keep scrapers out"),
         ("Score agent orders separately", "Own channel and thresholds in the fraud model"),
         ("Log in through loyalty, never a password", "Scoped OAuth the customer can revoke"),
         ("Cap the spend", "Limits and a step-up check for unusual baskets"),
         ("Keep a replayable record", "Which agent, for whom, with what permission, what it did"),
         ("Test your own bots for prompt injection", "Reviews, feeds and messages can carry hidden orders"),
         ("Write the liability rule", "Who pays when an agent buys the wrong thing")]
li = "".join(f'<div class="card" style="display:flex;gap:14px;align-items:flex-start;background:#fff;border:1px solid {LINE}"><div style="min-width:40px;height:40px;border-radius:50%;background:{TEAL};color:#fff;font-weight:900;font-size:19px;display:flex;align-items:center;justify-content:center">{i}</div><div><div style="font-weight:800;font-size:17px">{t}</div><div style="color:{MUTED};font-size:14.5px;margin-top:3px">{s}</div></div></div>' for i, (t, s) in enumerate(locks, 1))
page("07_seven_locks", f"""
<div class="k">Security · before you open the door</div>
<h1>Seven locks to fit before agents shop with you</h1>
<div class="sub">Attackers already use agents. Fraud engines were built for humans. Regulators want a mandate and a record.</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:20px">{li}
<div class="card" style="background:#FEF3C7;border:1px solid {AMBER};font-size:15px;line-height:1.45"><b>Regulator lens.</b> ADGM's FSRA set four checks for agents that handle money: identity, access, mandate and a decision record.</div></div>
""", 560, foot=f"Sources: Gambit Security, Unit 42, CNBC, ADGM FSRA via Garant, 2026 · {COPY}")
print("written:", sorted(p.name for p in OUT.glob("*.html")))
