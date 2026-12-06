"""Write the front page as one HTML file. Usage: python3 src/build.py out.html"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scenes import SCENES  # noqa: E402
from stories import BRIEFS, DATE_CHECK, LEADS, NUMBERS, PANELS, TIMELINE  # noqa: E402
from worldmap import world_map  # noqa: E402

E = html.escape
BADGE = {"CONFIRMED": "#1f7a3a", "OFFICIAL": "#1f4f8f", "REPORTED": "#b26a00", "CLAIM": "#6b3fa0"}
REGION = lambda s: s["kicker"].split(" · ")[0]


def panel(s, cls, sw, sh):
    return (f'<article class="p {cls}"><div class="art">{SCENES[s["scene"]](sw, sh)}'
            f'<span class="no">{s["id"]}</span><span class="tag">{E(s["tag"])}</span></div>'
            f'<div class="txt"><div class="kick">{E(s["kicker"])}</div><h2>{E(s["head"])}</h2><p>{E(s["body"])}</p>'
            + (f'<div class="why"><b>WHY IT MATTERS</b> {E(s["why"])}</div>' if "why" in s else "")
            + f'<div class="foot"><span class="src">5 Dec · {E(s["src"])}</span>'
              f'<span class="badge" style="background:{BADGE[s["badge"]]}">{s["badge"]}</span></div></div></article>')


def page():
    stories = LEADS + PANELS
    n_total = len(stories) + len(BRIEFS)
    regions = {"Europe", "Asia", "Middle East", "Africa", "North America", "South America"}
    pins = [(s["id"], s["lon"], s["lat"], "#b3261e" if s["id"] <= 3 else "#1d3557") for s in stories]
    nums = "".join(f'<div class="num"><b>{E(v)}</b><span>{E(t)}</span></div>' for v, t in NUMBERS)
    tl = "".join(f'<li><b>{E(t)}</b> {E(x)}</li>' for t, x in TIMELINE)
    leads = "".join(panel(s, "lead", 330, 70) for s in LEADS)
    row1 = "".join(panel(s, "small", 196, 58) for s in PANELS[:5])
    row2 = "".join(panel(s, "small", 196, 58) for s in PANELS[5:])
    briefs = "".join(f'<li><span class="bn">{n}</span><b>{E(p)}</b> {E(t)} <i>{E(src)}</i></li>'
                     for n, p, t, src, b in BRIEFS)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{Path(__file__).with_name('style.css').read_text()}</style></head>
<body><header>
 <div class="kicker">THE WORLD IN ONE DAY · EVERY STORY HAPPENED OR WAS FIRST REPORTED ON SAT 5 DEC 2026</div>
 <h1>Saturday 5 December 2026</h1>
 <div class="dek">Russian strikes kill 12 in Ukraine · Pakistan mine siege ends · Fort Hood gunman executed</div>
 <div class="count"><b>{n_total}</b>STORIES<br>6 REGIONS</div>
 <div class="hmap">{world_map(pins, 250, 90)}<span class="ml">PINS 1–13</span></div>
</header>
<section class="nums"><div class="numhead">SATURDAY<br>IN NUMBERS</div>{nums}</section>
<section class="tl"><span class="tlh">THE DAY IN UTC</span><ol>{tl}</ol></section>
<section class="leads">{leads}</section>
<section class="row">{row1}</section>
<section class="row">{row2}</section>
<section class="bottom"><div class="also"><div class="alsoh">ALSO ON SATURDAY 5 DECEMBER</div><ul>{briefs}</ul></div></section>
<footer><div class="check"><b>DATE CHECK · LEFT OUT, NOT 5 DEC:</b> {" · ".join(E(x) for x in DATE_CHECK)}</div>
<div class="legend">{''.join(f'<span class="badge" style="background:{c}">{k}</span> {E(d)} ' for k, c, d in [("CONFIRMED", BADGE["CONFIRMED"], "2+ outlets"), ("OFFICIAL", BADGE["OFFICIAL"], "gov't / army / league"), ("REPORTED", BADGE["REPORTED"], "one outlet"), ("CLAIM", BADGE["CLAIM"], "unverified")])}</div></footer>
</body></html>"""


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(page())
