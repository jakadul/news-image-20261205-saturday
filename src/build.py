"""Write the front page as one HTML file. Usage: python3 src/build.py out.html"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scenes import SCENES  # noqa: E402
from stories import BRIEFS, DATE_CHECK, LEADS, NUMBERS, PANELS, TIMELINE, coverage  # noqa: E402
from worldmap import world_map  # noqa: E402

E = html.escape
BADGE = {"CONFIRMED": "#1f7a3a", "OFFICIAL": "#1f4f8f", "REPORTED": "#b26a00", "CLAIM": "#6b3fa0"}
LEAD_ART = (330, 74)
SMALL_ART = (196, 62)
MAP = (324, 150)
NUM_COLOURS = ["#b3261e", "#1f7a3a", "#c25e00", "#6b3fa0", "#1f4f8f"]


def timeline_axis(items, w=920, h=42):
    """A 00:00-24:00 UTC axis with a dot per event; labels alternate above and below the line."""
    out = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">',
           f'<line x1="6" y1="{h / 2}" x2="{w - 6}" y2="{h / 2}" stroke="#13213a" stroke-width="2"/>']
    for hr in range(0, 25, 6):
        x = 6 + (w - 12) * hr / 24
        out.append(f'<line x1="{x:.0f}" y1="{h / 2 - 4}" x2="{x:.0f}" y2="{h / 2 + 4}" stroke="#13213a" stroke-width="1.5"/>')
    for i, (t, label) in enumerate(items):
        hh, mm = map(int, t.split(":"))
        x = 6 + (w - 12) * (hh + mm / 60) / 24
        y = 14 if i % 2 == 0 else h - 4
        anchor = "start" if x < 120 else "end" if x > w - 160 else "middle"
        out.append(f'<circle cx="{x:.1f}" cy="{h / 2}" r="5" fill="{NUM_COLOURS[i % 5]}" stroke="#fff" stroke-width="1.5"/>'
                   f'<text x="{x:.1f}" y="{y}" text-anchor="{anchor}" font-family="Inter" font-size="13" fill="#16181d">'
                   f'<tspan font-weight="800">{E(t)}</tspan> {E(label)}</text>')
    out.append("</svg>")
    return "".join(out)


def card(s, cls, art):
    why = f'<div class="why"><b>Why it matters</b> {E(s["why"])}</div>' if "why" in s else ""
    badge = f'<span class="badge" style="background:{BADGE[s["badge"]]}">{s["badge"]}</span>'
    if cls == "lead":  # leads: sources and badge in a footer line
        foot = f'<div class="foot"><span class="src">{E(s["src"])}</span>{badge}</div>'
        art_badge = ""
    else:  # small cards: the badge sits on the drawing's lower edge to leave room for text
        foot = f'<div class="foot"><span class="src">{E(s["src"])}</span></div>'
        art_badge = f'<span class="artbadge">{badge}</span>'
    return (f'<article class="p {cls}"><div class="art">{SCENES[s["scene"]](*art)}'
            f'<span class="no">{s["id"]}</span><span class="tag">{E(s["tag"])}</span>{art_badge}</div>'
            f'<div class="txt"><div class="kick">{E(s["kicker"])}</div><h2>{E(s["head"])}</h2>'
            f'<p>{E(s["body"])}</p>{why}{foot}</div></article>')


def page():
    n, n_cont, space, n_fields = coverage()
    reach = f'{n_cont} continents' + (' + space' if space else '')
    pins = [(s["id"], s["lon"], s["lat"], "#b3261e" if s in LEADS else "#1d3557") for s in LEADS + PANELS]
    nums = "".join(f'<div class="num"><b style="color:{c}">{E(v)}</b><span>{E(t)}</span></div>'
                   for (v, t), c in zip(NUMBERS, NUM_COLOURS))
    leads = "".join(card(s, "lead", LEAD_ART) for s in LEADS)
    row1 = "".join(card(s, "small", SMALL_ART) for s in PANELS[:5])
    row2 = "".join(card(s, "small", SMALL_ART) for s in PANELS[5:])
    briefs = "".join(f'<li><span class="bn">{num}</span><b>{E(place)}</b> {E(text)} <i>{E(src)}</i></li>'
                     for num, place, text, src, *_ in BRIEFS)
    legend = "".join(f'<span class="badge" style="background:{BADGE[k]}">{k}</span> {E(d)} '
                     for k, d in [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "gov't / army"),
                                  ("REPORTED", "one outlet"), ("CLAIM", "unverified")])
    return f"""<!doctype html><html><head><meta charset="utf-8">
<style>{Path(__file__).with_name('style.css').read_text()}</style></head>
<body><header>
 <div class="kicker">The world in one day · every story happened or was first reported on Sat 5 Dec 2026 · times UTC</div>
 <h1>Saturday <em>5 December</em> 2026</h1>
 <div class="dek">Russian strikes kill 12 in Ukraine · Pakistan mine siege ends · Fort Hood gunman executed</div>
 <div class="reach"><b>{n} stories</b><span>{reach}</span><span>{n_fields} fields · all dated 5 Dec</span></div>
</header>
<section class="nums"><div class="numhead">Saturday<br>in numbers</div>{nums}</section>
<section class="tl"><span class="tlh">The day<br>in UTC</span>{timeline_axis(TIMELINE)}</section>
<section class="leads">{leads}</section>
<section class="row">{row1}</section>
<section class="row">{row2}</section>
<section class="bottom">
 <div class="map"><div class="maph">Where it happened <span>pins = story numbers</span></div>{world_map(pins, *MAP)}</div>
 <div class="also"><div class="alsoh">Also on Saturday 5 December</div><ul>{briefs}</ul></div>
</section>
<footer><div class="check"><b>Date check · not 5 Dec:</b> {" · ".join(E(x) for x in DATE_CHECK)}</div>
<div class="legend">{legend} <span class="rec"><b>A record, not a forecast:</b> compiled 6 Dec from 5 Dec reports</span></div></footer>
</body></html>"""


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(page())
