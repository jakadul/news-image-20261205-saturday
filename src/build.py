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
LEAD_ART = (330, 66)
SMALL_ART = (160, 60)
MAP = (382, 160)


def card(s, cls, art):
    why = f'<div class="why"><b>Why it matters</b> {E(s["why"])}</div>' if "why" in s else ""
    src = f'<span class="src">{E(s["src"])}</span>' if cls == "lead" else ""
    return (f'<article class="p {cls}"><div class="art">{SCENES[s["scene"]](*art)}'
            f'<span class="no">{s["id"]}</span><span class="tag">{E(s["tag"])}</span></div>'
            f'<div class="txt"><div class="kick">{E(s["kicker"])}</div><h2>{E(s["head"])}</h2>'
            f'<p>{E(s["body"])}</p>{why}'
            f'<div class="foot">{src}<span class="badge" style="background:{BADGE[s["badge"]]}">{s["badge"]}</span>'
            f'</div></div></article>')


def page():
    n, n_cont, space, n_fields = coverage()
    reach = f'{n_cont} continents' + (' + space' if space else '')
    pins = [(s["id"], s["lon"], s["lat"], "#b3261e" if s in LEADS else "#1d3557") for s in LEADS + PANELS]
    nums = "".join(f'<div class="num"><b>{E(v)}</b><span>{E(t)}</span></div>' for v, t in NUMBERS)
    tl = "".join(f'<li><b>{E(t)}</b> {E(x)}</li>' for t, x in TIMELINE)
    leads = "".join(card(s, "lead", LEAD_ART) for s in LEADS)
    row1 = "".join(card(s, "small", SMALL_ART) for s in PANELS[:6])
    row2 = "".join(card(s, "small", SMALL_ART) for s in PANELS[6:])
    briefs = "".join(f'<li><span class="bn">{num}</span><b>{E(place)}</b> {E(text)} <i>{E(src)}</i></li>'
                     for num, place, text, src, *_ in BRIEFS)
    legend = "".join(f'<span class="badge" style="background:{BADGE[k]}">{k}</span> {E(d)} '
                     for k, d in [("CONFIRMED", "2+ outlets"), ("OFFICIAL", "gov't, army, league"),
                                  ("REPORTED", "one outlet"), ("CLAIM", "one side, unverified")])
    return f"""<!doctype html><html><head><meta charset="utf-8">
<style>{Path(__file__).with_name('style.css').read_text()}</style></head>
<body><header>
 <div class="kicker">The world in one day · every story happened or was first reported on Sat 5 Dec 2026</div>
 <h1>Saturday 5 December 2026</h1>
 <div class="dek">Russian strikes kill 12 in Ukraine · Pakistan mine siege ends · Fort Hood gunman executed</div>
 <div class="reach"><b>{n} stories</b><span>{reach}</span><span>{n_fields} fields · all dated 5 Dec</span></div>
</header>
<section class="nums"><div class="numhead">Saturday<br>in numbers</div>{nums}</section>
<section class="tl"><span class="tlh">The day in UTC</span><ol>{tl}</ol></section>
<section class="leads">{leads}</section>
<section class="row">{row1}</section>
<section class="row">{row2}</section>
<section class="bottom">
 <div class="map"><div class="maph">Where it happened <span>pins = story numbers · red = lead</span></div>{world_map(pins, *MAP)}</div>
 <div class="also"><div class="alsoh">Also on Saturday 5 December</div><ul>{briefs}</ul></div>
</section>
<footer><div class="check"><b>Date check · left out, not 5 Dec:</b> {" · ".join(E(x) for x in DATE_CHECK)}</div>
<div class="legend">{legend}</div></footer>
</body></html>"""


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(page())
