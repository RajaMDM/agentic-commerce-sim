"""Editorial-style graphics for the article (matches 03_mena_first_movers_v2).
Paper background, Calibri, thin rules, big numerals, no cards or pills.
Reads output/results.json for the two simulation graphics. Render with ./render.sh.
Every factual line on these graphics is sourced in the footer and in blog/ARTICLE_v4.md."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
R = json.loads((ROOT / "output" / "results.json").read_text())
A = json.loads((ROOT / "sim" / "assumptions.json").read_text())
OUT = ROOT / "charts"

PAPER, INK, MUTED, RULE = "#FFFDF8", "#111111", "#6B6B6B", "#D9D4CA"
CORAL, AMBER, TEAL = "#D7263D", "#E09A00", "#0E9F8E"
META, OPENAI, GOOGLE, CLAUDE = "#0866FF", "#10A37F", "#4285F4", "#D97757"
COPY = "© 2026 trykarkedekho.com. All rights reserved."
SYN_FOOT = "Synthetic data from a fictional retailer. Illustrative only. Model and assumptions: github.com/RajaMDM/agentic-commerce-sim"

FACE = ("@font-face{font-family:Calibri;src:url(fonts/Calibri.ttf)}"
        "@font-face{font-family:Calibri;font-weight:700 900;src:url(fonts/Calibrib.ttf)}"
        "@font-face{font-family:Calibri;font-style:italic;src:url(fonts/Calibrii.ttf)}")
CSS = FACE + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;background:{PAPER};color:{INK};padding:36px 54px;position:relative;overflow:hidden;font-family:Calibri,sans-serif}}
.lab{{font-weight:800;font-size:14px;letter-spacing:2.2px;text-transform:uppercase}}
.h{{font-weight:800;font-size:42px;line-height:1.08;margin-top:16px;max-width:1040px}}
.dek{{font-size:20px;color:{MUTED};margin-top:8px;max-width:1000px}}
.num{{font-weight:900;line-height:.9}}
.foot{{position:absolute;bottom:16px;left:54px;right:54px;border-top:1px solid {RULE};padding-top:8px;font-size:12.5px;color:{MUTED};display:flex;justify-content:space-between;gap:24px}}
"""


def stamp(text="Synthetic data"):
    return (f'<span style="border:2px solid {AMBER};color:{AMBER};padding:3px 10px;font-weight:900;'
            f'font-size:14px;letter-spacing:2px;text-transform:uppercase">{text}</span>')


def page(name, h, kicker, right, headline, dek, body, sources):
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body style="height:{h}px">
<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid {INK};padding-bottom:10px">
  <div class="lab">{kicker}</div><div class="lab" style="color:{MUTED}">{right}</div></div>
<div class="h">{headline}</div>
{f'<div class="dek">{dek}</div>' if dek else ''}
{body}
<div class="foot"><span>{sources}</span><span style="white-space:nowrap">{COPY}</span></div>
</body></html>"""
    (OUT / f"{name}.html").write_text(html)


# ---------------- cover ----------------
cover_body = f"""
<div style="display:flex;gap:46px;margin-top:6px">
 <div style="flex:1.2">
  <div style="font-weight:900;font-size:80px;line-height:.98;margin-top:6px">Your best customer just hired an <span style="color:{TEAL}">agent</span>.</div>
  <div style="font-size:24px;color:{MUTED};margin-top:22px;line-height:1.35;max-width:620px">Muse, Claude Duet and the new wave of AI agents. What is real, what is hype, and what retailers should do next.</div>
  <div style="display:flex;margin-top:30px;border-top:1px solid {RULE}">
   <div style="flex:1;padding:12px 14px 0 0"><div class="num" style="font-size:30px;color:{CORAL}">A</div><div style="font-weight:700;font-size:18px;margin-top:4px">Block it</div></div>
   <div style="flex:1;padding:12px 14px 0;border-left:1px solid {RULE}"><div class="num" style="font-size:30px;color:{AMBER}">B</div><div style="font-weight:700;font-size:18px;margin-top:4px">Let it in</div></div>
   <div style="flex:1;padding:12px 0 0 14px;border-left:1px solid {RULE}"><div class="num" style="font-size:30px;color:{TEAL}">C</div><div style="font-weight:700;font-size:18px;margin-top:4px">Own the door</div></div>
  </div>
 </div>
 <div style="width:300px">
  <div style="width:300px;height:430px;border:10px solid {INK};border-radius:38px;padding:20px 14px;background:#EEF6F1;font-size:16px;line-height:1.3">
   <div style="text-align:center;color:{MUTED};font-size:12px;letter-spacing:1px;text-transform:uppercase;margin-bottom:12px">Illustration</div>
   <div style="background:#D9FDD3;border-radius:12px 12px 3px 12px;padding:10px 12px;margin-left:34px">Reorder my usual groceries. Under Dh200. Ask me before checkout.</div>
   <div style="background:#fff;border-radius:12px 12px 12px 3px;padding:10px 12px;margin:10px 30px 0 0">Basket ready. <b>Dh184</b>. Two items swapped for stock. Approve?</div>
   <div style="margin:10px 30px 0 0;background:{TEAL};color:#fff;text-align:center;border-radius:8px;padding:8px;font-weight:700">Approve</div>
   <div style="margin-top:18px;border-top:1px dashed {AMBER};padding-top:10px;font-size:14px;color:#7A5200">The shopper never opened your app.</div>
  </div>
 </div>
</div>"""
page("cover", 630, "Agentic commerce · Gulf retail", "December 2026", "", "", cover_body,
     "Phone conversation is an illustration, not a real exchange.")

# ---------------- 01 visit disappears ----------------
def journey(steps, color):
    cells = ""
    for i, (t, sub, on) in enumerate(steps):
        style = f"color:{INK}" if on else "color:#A8A29A;text-decoration:line-through"
        cells += (f'<div style="flex:1;padding:0 12px;{"border-left:1px solid " + RULE if i else ""}">'
                  f'<div style="font-weight:900;font-size:15px;color:{color if on else "#C9C2B6"}">0{i+1}</div>'
                  f'<div style="font-weight:700;font-size:21px;margin-top:2px;{style}">{t}</div>'
                  f'<div style="font-size:15px;color:{MUTED};margin-top:2px">{sub}</div></div>')
    return f'<div style="display:flex;margin-top:10px">{cells}</div>'

today = [("Opens your app", "you know who they are", True), ("Sees a banner", "retail media", True), ("Adds a matching item", "cross-sell", True),
         ("Earns points", "loyalty grows", True), ("Checks out", "you learn for next time", True)]
agent = [("Asks the agent", "for example in WhatsApp", True), ("Banner", "no browsing, no ads seen", False), ("Matching item", "agent sticks to the list", False),
         ("Points", "lost on a guest checkout", False), ("Checks out", "the agent picks the match", True)]
v_body = f"""
<div style="margin-top:26px;border-top:1px solid {RULE};padding-top:14px">
 <div class="lab" style="color:{TEAL}">Today · the shopper visits</div>{journey(today, TEAL)}</div>
<div style="margin-top:24px;border-top:1px solid {RULE};padding-top:14px">
 <div class="lab" style="color:{CORAL}">With a personal agent · the agent visits for them</div>{journey(agent, CORAL)}</div>
<div style="display:flex;gap:18px;margin-top:28px;border-top:1px solid {RULE};padding-top:16px;align-items:flex-start">
 <div style="font-weight:900;font-size:80px;line-height:.6;color:{AMBER}">&ldquo;</div>
 <div><div style="font-size:26px;font-weight:700;line-height:1.25">In agentic commerce, a retailer can make a sale and never receive a visit.</div>
 <div style="font-size:15px;color:{MUTED};margin-top:6px">BCG, How Retailers Can Reinvent the Digital Flywheel for Agentic Commerce, 2026</div></div>
</div>"""
page("01_visit_disappears", 570, "What changes", "Same basket, two journeys", "A sale without a visit",
     "Struck-through steps are what an agent can skip unless the retailer builds for it.", v_body,
     "Concept based on BCG's digital flywheel (2026). Journey steps are illustrative.")

# ---------------- 02 public numbers ----------------
def stat(n, t, s, c, left_rule):
    return (f'<div style="flex:1;padding:14px 20px 0 {20 if left_rule else 0}px;{"border-left:1px solid " + RULE if left_rule else ""}">'
            f'<div class="num" style="font-size:60px;color:{c}">{n}</div>'
            f'<div style="font-size:19px;line-height:1.3;margin-top:10px">{t}</div>'
            f'<div style="font-size:13px;color:{MUTED};margin-top:8px">{s}</div></div>')

mena = [("50%", "of MENA consumers are ready for an AI assistant to shop for them", "Checkout.com, MENA Digital Commerce 2026", TEAL),
        ("55%", "name privacy as the main barrier", "Checkout.com, MENA Digital Commerce 2026", CORAL)]
glob = [("31%", "of Cyber Week shoppers tried a personal agent like Muse or Dots", "Salesforce, Cyber Week 2026", META),
        ("50%", "of agent-placed orders on Forter's network came from Muse, 4 to 10 Dec", "Forter network data", META),
        ("+72%", "better conversion for AI-referred visits on US Cyber Monday", "Adobe, via Motion and Gain", OPENAI),
        ("6%", "of retailers surveyed block agents. 42% open their data to any agent", "BCG retailer survey, 2026", AMBER)]
n_body = f"""
<div style="display:flex;margin-top:22px;border-top:1px solid {RULE}">
 <div style="flex:2;padding-right:24px">
  <div class="lab" style="color:{TEAL};margin-top:14px">In MENA</div>
  <div style="display:flex">{''.join(stat(*x, i > 0) for i, x in enumerate(mena))}</div>
 </div>
 <div style="flex:4;padding-left:24px;border-left:3px solid {INK}">
  <div class="lab" style="color:{META};margin-top:14px">Globally</div>
  <div style="display:flex">{''.join(stat(*x, i > 0) for i, x in enumerate(glob[:2]))}</div>
  <div style="display:flex;border-top:1px solid {RULE};margin-top:16px">{''.join(stat(*x, i > 0) for i, x in enumerate(glob[2:]))}</div>
 </div>
</div>"""
page("02_public_numbers", 620, "Published data, not modelled", "Cyber Week to December 2026", "Shoppers are ready. Trust is the gate.",
     "What the first agentic shopping season measured.", n_body,
     "Salesforce's AI-influenced sales figure is modelled by the vendor. Only the Checkout.com figures are from MENA.")

# ---------------- 04 scenarios (synthetic) ----------------
c = R["commerce"]
rows = [("open_web", "B. Let agents in, change nothing else", AMBER), ("own_the_door", "C. Own the door", TEAL)]
mx = max(c[k]["delta_y2_p90"] for k, _, _ in rows)
def bar(k, yk, col):
    v = c[k]; p10, p50, p90 = v[f"delta_{yk}_p10"], v[f"delta_{yk}_p50"], v[f"delta_{yk}_p90"]
    W = 410
    return (f'<div style="position:relative;height:34px;margin-top:6px">'
            f'<div style="position:absolute;left:0;top:6px;height:22px;width:{p50/mx*W:.0f}px;background:{col}"></div>'
            f'<div style="position:absolute;left:{p10/mx*W:.0f}px;top:16px;width:{(p90-p10)/mx*W:.0f}px;border-top:2px solid {INK}"></div>'
            f'<div style="position:absolute;left:{p10/mx*W:.0f}px;top:10px;height:14px;border-left:2px solid {INK}"></div>'
            f'<div style="position:absolute;left:{p90/mx*W:.0f}px;top:10px;height:14px;border-left:2px solid {INK}"></div>'
            f'<div style="position:absolute;left:{p90/mx*W+12:.0f}px;top:2px;font-weight:900;font-size:24px">+{p50/1e6:.0f}M</div></div>')
cols = ""
for i, (yl, yk, note) in enumerate([("Year 1", "y1", "Opening up pays first: no build cost."), ("Year 2", "y2", "Owning the door pays longer: shoppers stay identified.")]):
    lines = "".join(f'<div style="margin-top:14px"><div style="font-weight:700;font-size:17px;color:{col}">{lab}</div>{bar(k, yk, col)}</div>' for k, lab, col in rows)
    cols += (f'<div style="flex:1;{"padding-left:30px;border-left:1px solid " + RULE if i else "padding-right:30px"}">'
             f'<div class="num" style="font-size:44px;margin-top:14px">{yl}</div>{lines}'
             f'<div style="font-size:17px;color:{MUTED};margin-top:14px">{note}</div></div>')
s_body = f"""
<div style="display:flex;margin-top:20px;border-top:1px solid {RULE}">{cols}</div>
<div style="margin-top:20px;border-top:1px solid {RULE};padding-top:10px;font-size:16px;color:{MUTED}">
<b style="color:{CORAL}">A. Block agents</b> is the zero line. Bars show the median extra gross margin over blocking, in AED. The black line spans P10 to P90 across 2,000 runs.</div>"""
page("04_scenarios", 560, "Simulation · 2,000 runs · 24 months", stamp(), "Opening up pays first. Owning the door pays longer.",
     "Extra margin compared with blocking agents, for a fictional retailer.", s_body, SYN_FOOT)

# ---------------- 05 keep vs lose (synthetic) ----------------
sc = A["scenarios"]
metrics = [("Shoppers you still recognise", lambda k: f"{c[k]['identity_capture']:.0%}"),
           ("Cross-sell on agent orders", lambda k: f"{sc[k]['attach_rate_agent']:.0%}"),
           ("Agent orders served, 24 months", lambda k: f"{c[k]['agent_orders_24m_p50']/1e3:,.0f}k"),
           ("Fraud losses, 24 months", lambda k: f"AED {c[k]['fraud_24m_p50']/1e6:.1f}M"),
           ("Assumed chance of a major incident, year 1", lambda k: f"{A['security'][k]['p_major_incident_year']:.0%}")]
heads = [("block", "A. Block agents", CORAL), ("open_web", "B. Let agents in", AMBER), ("own_the_door", "C. Own the door", TEAL)]
hdr = "".join(f'<div style="flex:1;text-align:right;font-weight:800;font-size:19px;color:{col};border-bottom:4px solid {col};padding-bottom:6px">{lab}</div>' for _, lab, col in heads)
body_rows = "".join(
    f'<div style="display:flex;gap:24px;border-bottom:1px solid {RULE};padding:13px 0"><div style="flex:1.6;font-size:19px">{m}</div>'
    + "".join(f'<div style="flex:1;text-align:right;font-weight:800;font-size:24px">{f(k)}</div>' for k, _, _ in heads) + "</div>"
    for m, f in metrics)
k_body = f"""<div style="margin-top:24px"><div style="display:flex;gap:24px"><div style="flex:1.6"></div>{hdr}</div>{body_rows}</div>"""
page("05_keep_vs_lose", 560, "Simulation · what each choice keeps", stamp(), "Orders are only half the story",
     "Medians across 2,000 runs. Every input is an editable assumption.", k_body, SYN_FOOT)

# ---------------- 06 landscape ----------------
agents = [("meta.png", "Meta Muse", META, ["Shoppers", "WhatsApp, iOS, Android, web", "Free for most use, paid plans for heavier use",
                                            "Approval for every purchase. Never needs to see passwords or card details", "Live in six Gulf states, 11 local partners"]),
          ("openai.png", "OpenAI Dots", OPENAI, ["Shoppers", "Inside ChatGPT", "ChatGPT Wallet pays with a token, not your card number",
                                                  "Face ID or fingerprint before each purchase", "Not confirmed in the Gulf at time of writing"]),
          ("gemini.png", "Google Tasks", GOOGLE, ["Shoppers", "Inside Gemini", "Free in the US, Canada, Japan, Korea, Australia, India",
                                                   "Pays with Google Pay. Can call businesses for you", "Gulf not in the free launch list"]),
          ("claude.png", "Claude Duet", CLAUDE, ["Professionals and small business", "Own app on iOS, Android, Mac, web", "Pro, Max, Ultra and Team plans",
                                                  "Checks before sending or buying. Never directly sees passwords", "Live in the UAE. Runs the head office, not the shelf"])]
labels = ["Built for", "Lives in", "Access", "Payments and safety", "Gulf status"]
head = '<div style="flex:0.9"></div>' + "".join(
    f'<div style="flex:1;border-bottom:4px solid {col};padding-bottom:8px;display:flex;align-items:center;gap:10px">'
    f'<img src="logos/{lg}" style="width:34px;height:34px;object-fit:contain;border-radius:8px"><span style="font-weight:800;font-size:21px;color:{col}">{nm}</span></div>'
    for lg, nm, col, _ in agents)
grid = "".join(
    f'<div style="display:flex;gap:20px;border-bottom:1px solid {RULE};padding:10px 0{";background:#F6F1E7" if i == 4 else ""}">'
    f'<div class="lab" style="flex:0.9;font-size:12.5px;color:{MUTED};padding-top:3px">{lab}</div>'
    + "".join(f'<div style="flex:1;font-size:16.5px;line-height:1.3{";font-weight:700" if i == 4 else ""}">{a[3][i]}</div>' for a in agents) + "</div>"
    for i, lab in enumerate(labels))
l_body = f"""<div style="margin-top:22px"><div style="display:flex;gap:20px">{head}</div>{grid}</div>"""
page("06_landscape", 660, "Four agents, two jobs", "December 2026", "Shopper agents change how customers reach you. Work agents change how your teams run.",
     "", l_body, "Sources: Arab News, The National, OpenAI, The Verge, Anthropic, The Decoder, Absolute Geeks. Logos are trademarks of their owners.")

# ---------------- 07 seven locks ----------------
locks = [("Recognise good agents", "Bot rules that let verified agents in and keep scrapers out"),
         ("Score agent orders separately", "Their own channel and thresholds in the fraud model"),
         ("Log in through loyalty, never a password", "Scoped access the customer can revoke"),
         ("Cap the spend", "Limits and a step-up check for unusual baskets"),
         ("Keep a replayable record", "Which agent, for whom, with what permission, what it did"),
         ("Test your own bots for prompt injection", "Reviews, feeds and messages can carry hidden instructions"),
         ("Write the liability rule", "Who pays when an agent buys the wrong thing")]
def lock(i, t, s):
    return (f'<div style="display:flex;gap:16px;border-top:1px solid {RULE};padding:11px 0">'
            f'<div class="num" style="font-size:36px;color:{TEAL};width:52px">0{i}</div>'
            f'<div><div style="font-weight:800;font-size:20px">{t}</div><div style="font-size:16px;color:{MUTED};margin-top:2px">{s}</div></div></div>')
left = "".join(lock(i, *x) for i, x in enumerate(locks[:4], 1))
right = "".join(lock(i, *x) for i, x in enumerate(locks[4:], 5))
reg = (f'<div style="border-top:3px solid {INK};padding-top:10px;margin-top:6px"><div class="lab" style="color:{AMBER}">Regulator lens</div>'
       f'<div style="font-size:17px;line-height:1.35;margin-top:6px">ADGM\'s FSRA set four checks before an AI agent handles client money: <b>identity, access, mandate</b> and a <b>decision record</b> the firm can replay.</div></div>')
k7 = f"""<div style="display:flex;gap:40px;margin-top:20px"><div style="flex:1">{left}</div><div style="flex:1">{right}{reg}</div></div>"""
page("07_seven_locks", 580, "Security · before you open the door", "Seven controls", "Seven locks to fit before agents shop with you",
     "Attackers already use agents, and fraud checks were built for human shoppers.", k7,
     "Sources: Gambit Security, Palo Alto Networks Unit 42, CNBC, ADGM FSRA via Garant. The seven controls are the author's recommendations.")
print("editorial graphics written")
