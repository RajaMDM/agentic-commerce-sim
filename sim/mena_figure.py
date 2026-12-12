"""Editorial-style 'first movers' graphic with public brand logos (identification only).
Writes charts/03_mena_first_movers_v2.html. Render: see render.sh."""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "charts"
INK, MUTED, RULE, PAPER = "#111111", "#6B6B6B", "#D9D4CA", "#FFFDF8"
META, CAREEM, CLAUDE = "#0866FF", "#00A651", "#D97757"

partners = [("carrefouruae.png", "Carrefour"), ("noon.png", "noon"), ("careem.png", "Careem"), ("bayut.png", "Bayut"),
            ("dubizzle.png", "dubizzle"), ("landmarkgroup.png", "Landmark"), ("faces.png", "FACES"), ("myaster.png", "myAster"),
            ("ananinja.png", "Ninja"), ("salla.png", "Salla"), ("lulu.jpg", "LuLu")]


def tile(src, name):
    if src == "lulu.jpg":  # wide wordmark with whitespace: zoom into the centre
        img = '<div style="width:52px;height:52px;border-radius:10px;background:#fff url(logos/lulu.jpg) center/115% no-repeat;border:1px solid #EEE;box-sizing:border-box;margin:0 auto"></div>'
        return f'<div style="text-align:center;width:62px">{img}<div style="font:600 11.5px Calibri;color:{INK};margin-top:5px">{name}</div></div>'
    img = (f'<img src="logos/{src}" style="width:52px;height:52px;object-fit:contain;border-radius:10px">' if src else
           f'<div style="width:52px;height:52px;border-radius:10px;background:#E8F5E9;color:#1B5E20;font:800 15px Calibri;display:flex;align-items:center;justify-content:center">LuLu</div>')
    return f'<div style="text-align:center;width:62px">{img}<div style="font:600 11.5px Calibri;color:{INK};margin-top:5px">{name}</div></div>'


def day(dow, date, logos, text, color):
    imgs = "".join(f'<img src="logos/{l}" style="width:34px;height:34px;object-fit:contain;border-radius:8px;margin-right:6px">' for l in logos)
    return f'''<div style="flex:1;position:relative;padding-top:26px">
      <div style="position:absolute;top:-7px;left:0;width:14px;height:14px;border-radius:50%;background:{color};border:3px solid {PAPER}"></div>
      <div style="font:800 12px Calibri;letter-spacing:2px;color:{color}">{dow} {date}</div>
      <div style="display:flex;align-items:center;margin-top:8px">{imgs}</div>
      <div style="font:16px/1.35 Calibri;margin-top:8px;max-width:330px">{text}</div></div>'''


html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Calibri;src:url(fonts/Calibri.ttf)}}@font-face{{font-family:Calibri;font-weight:700 900;src:url(fonts/Calibrib.ttf)}}@font-face{{font-family:Calibri;font-style:italic;src:url(fonts/Calibrii.ttf)}}@font-face{{font-family:Calibri;font-weight:700 900;font-style:italic;src:url(fonts/Calibriz.ttf)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:690px;background:{PAPER};color:{INK};padding:38px 54px;position:relative;overflow:hidden;font-family:Calibri}}
.num{{font:900 54px Calibri;line-height:.9}}
.lab{{font:800 13px Calibri;letter-spacing:2.2px;text-transform:uppercase}}
</style></head><body>
<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid {INK};padding-bottom:10px">
  <div class="lab" style="color:{INK}">The week the Gulf got agents</div>
  <div class="lab" style="color:{MUTED}">10 and 11 December 2026</div>
</div>
<div style="font:700 40px/1.1 Calibri;margin-top:16px;max-width:1000px">Three ways the region's first movers plugged in</div>

<div style="display:flex;gap:28px;margin-top:26px;border-top:2px solid {RULE}">
  {day("THU", "10 DEC", ["careem.png"], "Careem launches <b>AskCareem</b> in beta for Careem Plus members in Dubai and Amman.", CAREEM)}
  {day("THU", "10 DEC", ["meta.png", "claude.png"], "<b>Muse</b> goes live in six Gulf states with 11 local partners. <b>Claude Duet</b> opens in 150+ countries, UAE included.", META)}
  {day("FRI", "11 DEC", ["emiratesnbd.png", "anthropic.png"], "<b>Emirates NBD</b> teams up with Anthropic to put Claude and Claude Code into its software engineering.", CLAUDE)}
</div>

<div style="display:flex;margin-top:30px;border-top:1px solid {RULE};padding-top:22px">
  <div style="flex:1.5;padding-right:22px;border-right:1px solid {RULE}">
    <div style="display:flex;gap:14px;align-items:flex-end"><div class="num" style="color:{META}">01</div><div><div class="lab" style="color:{META}">Plug into Muse</div><div style="font:15px Calibri;color:{MUTED};margin-top:3px">Link your account, or let Muse walk the website</div></div></div>
    <div style="display:grid;grid-template-columns:repeat(6,62px);gap:14px 12px;margin-top:20px">{''.join(tile(s, n) for s, n in partners)}</div>
  </div>
  <div style="flex:1;padding:0 26px;border-right:1px solid {RULE}">
    <div style="display:flex;gap:14px;align-items:flex-end"><div class="num" style="color:{CAREEM}">02</div><div><div class="lab" style="color:{CAREEM}">Build your own too</div><div style="font:15px Calibri;color:{MUTED};margin-top:3px">Join Muse, keep your door</div></div></div>
    <div style="display:flex;align-items:center;gap:12px;margin-top:18px"><img src="logos/careem.png" style="width:56px;height:56px;border-radius:12px"><div style="font:700 24px Calibri">AskCareem</div></div>
    <div style="font:italic 17px/1.4 Calibri;margin-top:14px;border-left:3px solid {CAREEM};padding-left:12px">"An agent is only as useful as what it can get done in the real world."</div>
    <div style="font:12.5px Calibri;color:{MUTED};margin-top:8px">Magnus Olsson, co-founder, Careem</div>
  </div>
  <div style="flex:1;padding-left:26px">
    <div style="display:flex;gap:14px;align-items:flex-end"><div class="num" style="color:{CLAUDE}">03</div><div><div class="lab" style="color:{CLAUDE}">Work agents inside</div><div style="font:15px Calibri;color:{MUTED};margin-top:3px">Faster teams, not shoppers</div></div></div>
    <div style="display:flex;align-items:center;gap:12px;margin-top:18px"><img src="logos/emiratesnbd.png" style="width:44px;height:44px;object-fit:contain"><div style="font:16px/1.3 Calibri"><b>Emirates NBD</b><br>Claude and Claude Code in software engineering</div></div>
    <div style="display:flex;align-items:center;gap:12px;margin-top:14px"><img src="logos/salesforce.svg" style="width:44px;height:44px;object-fit:contain"><div style="font:16px/1.3 Calibri"><b>Salesforce, Saudi</b><br>Claudeforce brings Claude into Salesforce data</div></div>
    <div style="font:13px/1.4 Calibri;color:{MUTED};margin-top:14px">No public MENA Duet rollout found yet.</div>
  </div>
</div>

<div style="position:absolute;bottom:16px;left:54px;right:54px;border-top:1px solid {RULE};padding-top:8px;font:11.5px Calibri;color:{MUTED};display:flex;justify-content:space-between">
  <span>Sources: Arab News, The National, Careem, Anthropic, WAM, Arabian Business. Logos are trademarks of their owners, shown for identification only.</span>
  <span>© 2026 trykarkedekho.com. All rights reserved.</span>
</div>
</body></html>"""
(OUT / "03_mena_first_movers_v2.html").write_text(html)
print("written")
