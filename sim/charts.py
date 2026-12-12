"""Render dark-theme charts (HTML) from output/results.json. Then: shot-scraper -> PNG (see Makefile/README)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
R = json.loads((ROOT / "output" / "results.json").read_text())
A = json.loads((ROOT / "sim" / "assumptions.json").read_text())
OUT = ROOT / "charts"
OUT.mkdir(exist_ok=True)

NAVY, PANEL, TEAL, AMBER, RED, TXT, MUTED = "#0b1626", "#12223a", "#2ec4b6", "#f4a261", "#e76f51", "#e8eef5", "#8fa3bf"
FOOT = "Synthetic data · fictional retailer · github.com/RajaMDM/agentic-commerce-sim · © 2026 trykarkedekho.com. All rights reserved."


def page(body, h=630, foot=FOOT):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:{h}px;background:{NAVY};color:{TXT};font-family:-apple-system,'Segoe UI',Calibri,sans-serif;padding:44px 56px;position:relative;overflow:hidden}}
.k{{color:{TEAL};font-size:15px;letter-spacing:2px;text-transform:uppercase;font-weight:600}}
h1{{font-size:34px;margin:8px 0 6px;font-weight:700}}
.sub{{color:{MUTED};font-size:17px}}
.foot{{position:absolute;bottom:18px;left:56px;right:56px;color:{MUTED};font-size:12px}}
.card{{background:{PANEL};border-radius:14px;padding:20px 22px}}
</style></head><body>{body}<div class="foot">{foot}</div></body></html>"""


# 1. Scenario chart: margin vs blocking, Y1 and Y2, P10-P90 whiskers
c = R["commerce"]
items = [("open_web", "B. Let agents in,\ndo nothing else", AMBER), ("own_the_door", "C. Own the door\n(connector + loyalty ID)", TEAL)]
maxv = max(c[k]["delta_y2_p90"] for k, _, _ in items) * 1.1
W, H, x0, y0 = 1088, 380, 70, 340
scale = (H - 70) / maxv
svg = [f'<svg width="{W}" height="{H+20}">']
for g in range(0, int(maxv / 1e6) + 1, 10):
    y = y0 - g * 1e6 * scale
    svg.append(f'<line x1="{x0}" x2="{W}" y1="{y}" y2="{y}" stroke="#1e3252"/><text x="{x0-10}" y="{y+5}" fill="{MUTED}" font-size="13" text-anchor="end">+{g}M</text>')
svg.append(f'<line x1="{x0}" x2="{W}" y1="{y0}" y2="{y0}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"/>')
svg.append(f'<text x="{W}" y="{y0+22}" fill="{RED}" font-size="13" text-anchor="end">A. Block agents = baseline (0)</text>')
groups = [("Year 1", "y1"), ("Year 2", "y2")]
gx = [x0 + 80, x0 + 560]
for (gl, yk), gxx in zip(groups, gx):
    svg.append(f'<text x="{gxx+170}" y="{y0+48}" fill="{TXT}" font-size="18" font-weight="700" text-anchor="middle">{gl}</text>')
    for i, (k, label, col) in enumerate(items):
        v = c[k]
        p50, p10, p90 = v[f"delta_{yk}_p50"], v[f"delta_{yk}_p10"], v[f"delta_{yk}_p90"]
        bx = gxx + i * 190
        top = y0 - p50 * scale
        svg.append(f'<rect x="{bx}" y="{top}" width="150" height="{p50*scale}" rx="6" fill="{col}" opacity="0.9"/>')
        cx = bx + 75
        svg.append(f'<line x1="{cx}" x2="{cx}" y1="{y0-p90*scale}" y2="{y0-p10*scale}" stroke="{TXT}" stroke-width="2"/>')
        for yy in (p90, p10):
            svg.append(f'<line x1="{cx-12}" x2="{cx+12}" y1="{y0-yy*scale}" y2="{y0-yy*scale}" stroke="{TXT}" stroke-width="2"/>')
        svg.append(f'<text x="{cx}" y="{y0-p90*scale-12}" fill="{TXT}" font-size="17" font-weight="700" text-anchor="middle">+{p50/1e6:.1f}M</text>')
svg.append("</svg>")
legend = "".join(f'<span style="display:inline-block;margin-right:28px"><span style="display:inline-block;width:14px;height:14px;background:{col};border-radius:3px;margin-right:8px;vertical-align:-2px"></span>{label.replace(chr(10)," ")}</span>' for _, label, col in items)
(OUT / "01_scenarios.html").write_text(page(f"""
<div class="k">Simulation · 2,000 runs · 24 months</div>
<h1>Year one rewards whoever opens the door. Year two rewards whoever owns it.</h1>
<div class="sub">Extra gross margin vs blocking agents, AED. Bar = median. Whisker = P10 to P90.</div>
<div style="margin-top:14px;font-size:15px">{legend}</div>
<div style="margin-top:6px">{''.join(svg)}</div>""", 680))

# 2. What each choice keeps
sc = A["scenarios"]
rows = [
    ("Customer identity kept", lambda k: f"{c[k]['identity_capture']:.0%}"),
    ("Cross-sell attach rate", lambda k: f"{sc[k]['attach_rate_agent']:.0%}" if k != "block" else "18%*"),
    ("Agent orders, 24 months", lambda k: f"{c[k]['agent_orders_24m_p50']/1e3:,.0f}k"),
    ("Fraud losses, 24 months", lambda k: f"AED {c[k]['fraud_24m_p50']/1e6:.1f}M"),
    ("Chance of major incident, yr 1", lambda k: f"{A['security'][k]['p_major_incident_year']:.0%}"),
]
cols = [("block", "A. Block agents", RED), ("open_web", "B. Let agents in", AMBER), ("own_the_door", "C. Own the door", TEAL)]
cards = ""
for k, label, col in cols:
    lines = "".join(f'<div style="display:flex;justify-content:space-between;padding:11px 0;border-bottom:1px solid #1e3252"><span style="color:{MUTED};font-size:15px">{n}</span><span style="font-size:19px;font-weight:700">{f(k)}</span></div>' for n, f in rows)
    cards += f'<div class="card" style="flex:1;border-top:4px solid {col}"><div style="color:{col};font-size:20px;font-weight:700;margin-bottom:8px">{label}</div>{lines}</div>'
(OUT / "02_keep_vs_lose.html").write_text(page(f"""
<div class="k">What each choice keeps, and what it costs</div>
<h1>Orders are only half the story</h1>
<div class="sub">Medians across 2,000 runs. *Blocked agents send few orders, so most attach comes from your own channels.</div>
<div style="display:flex;gap:22px;margin-top:26px">{cards}</div>""", 630))

# 3. Landscape
ag = [
    ("Meta Muse", "Consumers", "WhatsApp, iOS, Android, web", "Free, paid tiers for heavy use", "Approval per purchase, credentials isolated", "Live in GCC with local retail partners", TEAL),
    ("OpenAI Dots", "Consumers", "Inside ChatGPT", "Paid ChatGPT plans", "Wallet with network tokens + biometric check", "Retail partners in US, UK, Korea", AMBER),
    ("Google Tasks (ex Spark)", "Consumers", "Inside Gemini", "Free in 6 launch countries", "Agent Payments Protocol (AP2)", "Calls stores to check price and stock (US)", "#a78bfa"),
    ("Claude Duet", "Professionals, small business", "Own app, iOS, Android, Mac, web", "Included in paid Claude plans", "Never sees credentials, approval for payments", "Head-office productivity, not shopping", "#60a5fa"),
]
hdr = ["Built for", "Lives in", "Price", "Payments and safety", "Retail relevance"]
cards = ""
for name, *vals, col in ag:
    lines = "".join(f'<div style="padding:7px 0;border-bottom:1px solid #1e3252"><div style="color:{MUTED};font-size:12px;text-transform:uppercase;letter-spacing:1px">{h}</div><div style="font-size:15px;margin-top:2px">{v}</div></div>' for h, v in zip(hdr, vals))
    cards += f'<div class="card" style="flex:1;border-top:4px solid {col}"><div style="color:{col};font-size:19px;font-weight:700;margin-bottom:6px">{name}</div>{lines}</div>'
(OUT / "03_landscape.html").write_text(page(f"""
<div class="k">December 2026</div>
<h1>Four agents, two different jobs</h1>
<div class="sub">Consumer agents change how customers reach you. Work agents change how your teams run.</div>
<div style="display:flex;gap:16px;margin-top:22px">{cards}</div>""", 640, "Sources: Meta, OpenAI, Google, Anthropic announcements, Dec 2026 · © 2026 trykarkedekho.com. All rights reserved."))

# Cover
(OUT / "cover.html").write_text(page(f"""
<div style="margin-top:70px" class="k">Agentic commerce · Gulf retail · December 2026</div>
<div style="font-size:68px;font-weight:800;line-height:1.05;margin-top:18px">Your next customer<br>is <span style="color:{TEAL}">software</span>.</div>
<div style="font-size:24px;color:{MUTED};margin-top:24px;max-width:900px">Muse, Claude Duet and the agents arriving at once. What is real, what is hype, and what retailers should do next.</div>
<div style="margin-top:34px;font-size:18px;color:{AMBER}">Block it, let it in, or own the door.</div>""", 630))
print("charts written to", OUT)
