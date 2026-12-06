"""Hand-drawn SVG scenes, one per illustrated story. Each returns an <svg> sized to fill its box (w x h)."""


def _svg(w, h, body, bg):
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" '
            f'xmlns="http://www.w3.org/2000/svg"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


def _grad(i, top, bot):
    return (f'<defs><linearGradient id="g{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bot}"/></linearGradient></defs>')


def ukraine(w, h):
    b = _grad("uk", "#0b1830", "#2c3d63")
    b += f'<rect width="{w}" height="{h}" fill="url(#guk)"/>'
    # stars
    for x, y in [(30, 14), (90, 26), (150, 10), (210, 30), (250, 16), (300, 8)]:
        b += f'<circle cx="{x * w / 320:.0f}" cy="{y}" r="1.2" fill="#dfe8ff"/>'
    # missile trails coming down from the right
    for x0, y0, x1, y1 in [(w, 6, w * .62, h * .55), (w * .9, 0, w * .38, h * .5), (w * .8, 0, w * .2, h * .62)]:
        b += (f'<line x1="{x0:.0f}" y1="{y0}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#ffcc66" stroke-width="2" '
              f'stroke-dasharray="7 4" opacity=".8"/><circle cx="{x1:.0f}" cy="{y1:.0f}" r="3.5" fill="#fff3c4"/>')
    # Dnipro river and dam
    b += f'<rect x="0" y="{h - 26}" width="{w}" height="26" fill="#22476e"/>'
    b += f'<rect x="{w * .52:.0f}" y="{h - 34}" width="{w * .48:.0f}" height="10" fill="#8a96a6"/>'
    for i in range(7):
        b += f'<rect x="{w * .54 + i * w * .065:.0f}" y="{h - 26}" width="5" height="26" fill="#6b7787"/>'
    b += f'<rect x="{w * .7:.0f}" y="{h - 44}" width="22" height="10" fill="#d33" /><text x="{w * .7 + 11:.0f}" y="{h - 36}" font-size="8" fill="#fff" text-anchor="middle" font-weight="800" font-family="Inter">X</text>'
    # apartment blocks, one burning
    xs = [8, 46, 84, 122, 160]
    for i, x in enumerate(xs):
        hh = [70, 92, 60, 84, 66][i]
        x = x * w / 340
        b += f'<rect x="{x:.0f}" y="{h - 26 - hh}" width="32" height="{hh}" fill="#3a4766"/>'
        for r in range(3, hh - 6, 12):
            for c in range(4, 30, 9):
                lit = (r + c + i) % 3 == 0
                b += f'<rect x="{x + c:.0f}" y="{h - 26 - hh + r}" width="5" height="6" fill="{"#ffd77a" if lit else "#24304a"}"/>'
    fx = xs[1] * w / 340 + 16
    b += (f'<ellipse cx="{fx:.0f}" cy="{h - 112}" rx="20" ry="26" fill="#ff7a1a" opacity=".9"/>'
          f'<ellipse cx="{fx:.0f}" cy="{h - 104}" rx="11" ry="16" fill="#ffd34d"/>'
          f'<ellipse cx="{fx + 10:.0f}" cy="{h - 140}" rx="22" ry="12" fill="#4b4b55" opacity=".85"/>')
    return _svg(w, h, b, "#0b1830")


def rekodiq(w, h):
    b = _grad("rd", "#f2c27a", "#e7a35a")
    b += f'<rect width="{w}" height="{h}" fill="url(#grd)"/>'
    b += f'<path d="M0 {h * .55} L{w * .18} {h * .3} L{w * .34} {h * .5} L{w * .52} {h * .22} L{w * .72} {h * .48} L{w * .88} {h * .3} L{w} {h * .45} L{w} {h} L0 {h}Z" fill="#b8743f"/>'
    b += f'<rect y="{h * .72}" width="{w}" height="{h * .28}" fill="#c98b4f"/>'
    # headframe / processing plant
    hx = w * .62
    b += (f'<path d="M{hx} {h * .72} L{hx + 24} {h * .28} L{hx + 48} {h * .72}" fill="none" stroke="#3b2a1f" stroke-width="4"/>'
          f'<line x1="{hx + 10}" y1="{h * .5}" x2="{hx + 38}" y2="{h * .5}" stroke="#3b2a1f" stroke-width="3"/>'
          f'<circle cx="{hx + 24}" cy="{h * .28}" r="7" fill="none" stroke="#3b2a1f" stroke-width="3"/>')
    # camp huts
    for i in range(4):
        x = w * .08 + i * 46
        b += f'<rect x="{x:.0f}" y="{h * .6:.0f}" width="38" height="{h * .14:.0f}" fill="#eef0f2" stroke="#7a6a5a"/>'
    # smoke
    for i, (dx, r) in enumerate([(0, 14), (14, 18), (30, 22)]):
        b += f'<circle cx="{w * .22 + dx:.0f}" cy="{h * .45 - i * 14:.0f}" r="{r}" fill="#4a4a4a" opacity="{.75 - i * .15}"/>'
    # army trucks
    for i in range(3):
        x = w * .06 + i * 70
        b += (f'<rect x="{x:.0f}" y="{h * .8:.0f}" width="44" height="14" fill="#4d5a35"/>'
              f'<rect x="{x + 30:.0f}" y="{h * .76:.0f}" width="14" height="10" fill="#4d5a35"/>'
              f'<circle cx="{x + 10:.0f}" cy="{h * .8 + 15:.0f}" r="4" fill="#222"/><circle cx="{x + 36:.0f}" cy="{h * .8 + 15:.0f}" r="4" fill="#222"/>')
    return _svg(w, h, b, "#f2c27a")


def forthood(w, h):
    b = _grad("fh", "#7f93b0", "#d6c6a8")
    b += f'<rect width="{w}" height="{h}" fill="url(#gfh)"/>'
    b += f'<rect y="{h * .7}" width="{w}" height="{h * .3}" fill="#8f8a6e"/>'
    # warehouse
    b += (f'<rect x="{w * .08}" y="{h * .32}" width="{w * .56}" height="{h * .4}" fill="#c9c2b0" stroke="#6c6658"/>'
          f'<path d="M{w * .06} {h * .34} L{w * .36} {h * .14} L{w * .66} {h * .34}Z" fill="#8c8576"/>'
          f'<rect x="{w * .24}" y="{h * .44}" width="{w * .24}" height="{h * .28}" fill="#4a4740"/>')
    for i in range(6):
        b += f'<line x1="{w * .24}" y1="{h * .44 + i * h * .045:.0f}" x2="{w * .48}" y2="{h * .44 + i * h * .045:.0f}" stroke="#625e55" stroke-width="1.5"/>'
    # flagpole and US flag
    fx = w * .8
    b += f'<line x1="{fx}" y1="{h * .1}" x2="{fx}" y2="{h * .72}" stroke="#555" stroke-width="3"/>'
    fw, fh = 56, 32
    for i in range(7):
        b += f'<rect x="{fx}" y="{h * .1 + i * fh / 7:.1f}" width="{fw}" height="{fh / 7 + .3:.1f}" fill="{"#b22234" if i % 2 == 0 else "#ffffff"}"/>'
    b += f'<rect x="{fx}" y="{h * .1}" width="{fw * .42:.0f}" height="{fh * 4 / 7:.1f}" fill="#3c3b6e"/>'
    b += (f'<text x="{w * .36}" y="{h * .93}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="15" fill="#2e2a20">'
          f'FORT HOOD · TEXAS</text>')
    return _svg(w, h, b, "#7f93b0")


def gaza(w, h):
    b = _grad("gz", "#4d5866", "#8693a0")
    b += f'<rect width="{w}" height="{h}" fill="url(#ggz)"/>'
    for i in range(26):
        x = (i * 37) % w
        y = (i * 23) % (h * .6)
        b += f'<line x1="{x}" y1="{y:.0f}" x2="{x - 6}" y2="{y + 14:.0f}" stroke="#cfe0ee" stroke-width="1.3" opacity=".8"/>'
    for i in range(5):
        x = 6 + i * w / 5
        b += f'<path d="M{x:.0f} {h * .78:.0f} L{x + w / 10:.0f} {h * .42:.0f} L{x + w / 5 - 6:.0f} {h * .78:.0f}Z" fill="{["#e9e1cf", "#d8cdb4", "#efe7d6"][i % 3]}" stroke="#8a7f6a"/>'
    b += f'<rect y="{h * .72:.0f}" width="{w}" height="{h * .28:.0f}" fill="#5f7f96" opacity=".92"/>'
    for i in range(4):
        b += f'<path d="M{i * w / 4 + 4:.0f} {h * .84:.0f} q10 -5 20 0 t20 0" fill="none" stroke="#cfe3f0" stroke-width="1.5"/>'
    return _svg(w, h, b, "#4d5866")


def tunnel(w, h):
    b = f'<rect width="{w}" height="{h}" fill="#3e5a3a"/>'
    b += f'<rect y="{h * .78:.0f}" width="{w}" height="{h * .22:.0f}" fill="#555"/>'
    cx, r = w / 2, h * .62
    b += f'<path d="M{cx - r * 1.05:.0f} {h * .8:.0f} A{r * 1.05:.0f} {r * 1.05:.0f} 0 0 1 {cx + r * 1.05:.0f} {h * .8:.0f}Z" fill="#9a9a90"/>'
    b += f'<path d="M{cx - r * .82:.0f} {h * .8:.0f} A{r * .82:.0f} {r * .82:.0f} 0 0 1 {cx + r * .82:.0f} {h * .8:.0f}Z" fill="#1d1d1f"/>'
    b += f'<ellipse cx="{cx:.0f}" cy="{h * .6:.0f}" rx="{r * .5:.0f}" ry="{h * .22:.0f}" fill="#ff6a1a" opacity=".85"/>'
    b += f'<ellipse cx="{cx:.0f}" cy="{h * .66:.0f}" rx="{r * .3:.0f}" ry="{h * .14:.0f}" fill="#ffd24a"/>'
    b += f'<ellipse cx="{cx:.0f}" cy="{h * .3:.0f}" rx="{r * .7:.0f}" ry="{h * .12:.0f}" fill="#2d2d30" opacity=".9"/>'
    b += f'<rect x="{cx - 22:.0f}" y="{h * .7:.0f}" width="44" height="{h * .1:.0f}" fill="#2a4f7a"/>'
    return _svg(w, h, b, "#3e5a3a")


def riyadh(w, h):
    b = _grad("ry", "#0f1d3a", "#33496e")
    b += f'<rect width="{w}" height="{h}" fill="url(#gry)"/>'
    b += (f'<path d="M{w * .05} {h} Q{w * .4} {h * .1} {w * .66} {h * .3}" fill="none" stroke="#9fd4ff" stroke-width="2" stroke-dasharray="4 3"/>'
          f'<path d="M{w} {h * .05} L{w * .66} {h * .3}" stroke="#ffb347" stroke-width="2"/>')
    b += f'<circle cx="{w * .66:.0f}" cy="{h * .3:.0f}" r="14" fill="#ffd36b"/><circle cx="{w * .66:.0f}" cy="{h * .3:.0f}" r="22" fill="none" stroke="#ffd36b" stroke-width="2" opacity=".6"/>'
    # skyline with the Kingdom Centre's arch
    sx = [(0.02, .3), (.12, .22), (.2, .36), (.3, .18), (.56, .26), (.66, .2), (.78, .32), (.88, .24)]
    for x, hh in sx:
        b += f'<rect x="{w * x:.0f}" y="{h * (1 - hh):.0f}" width="{w * .08:.0f}" height="{h * hh:.0f}" fill="#16213a"/>'
    kx = w * .44
    b += f'<path d="M{kx - 16:.0f} {h} L{kx - 12:.0f} {h * .42:.0f} Q{kx:.0f} {h * .3:.0f} {kx + 12:.0f} {h * .42:.0f} L{kx + 16:.0f} {h}Z" fill="#16213a"/>'
    b += f'<path d="M{kx - 8:.0f} {h * .46:.0f} Q{kx:.0f} {h * .36:.0f} {kx + 8:.0f} {h * .46:.0f}Z" fill="#33496e"/>'
    return _svg(w, h, b, "#0f1d3a")


def tanker(w, h):
    b = _grad("tk", "#f3b26b", "#f6d9a6")
    b += f'<rect width="{w}" height="{h}" fill="url(#gtk)"/>'
    b += f'<rect y="{h * .66:.0f}" width="{w}" height="{h * .34:.0f}" fill="#2f6f8f"/>'
    hx, hy = w * .12, h * .56
    b += f'<path d="M{hx:.0f} {hy:.0f} L{w * .86:.0f} {hy:.0f} L{w * .8:.0f} {h * .72:.0f} L{hx + 8:.0f} {h * .72:.0f}Z" fill="#7d2b22"/>'
    b += f'<rect x="{w * .7:.0f}" y="{h * .4:.0f}" width="{w * .1:.0f}" height="{h * .16:.0f}" fill="#e8e2d6"/>'
    b += f'<ellipse cx="{w * .36:.0f}" cy="{h * .46:.0f}" rx="22" ry="16" fill="#ff6a1a"/><ellipse cx="{w * .36:.0f}" cy="{h * .5:.0f}" rx="12" ry="8" fill="#ffd24a"/>'
    b += f'<ellipse cx="{w * .32:.0f}" cy="{h * .22:.0f}" rx="34" ry="14" fill="#3a3a3a" opacity=".8"/>'
    b += (f'<circle cx="{w * .88:.0f}" cy="{h * .2:.0f}" r="13" fill="#fff" stroke="#6b3fa0" stroke-width="3"/>'
          f'<text x="{w * .88:.0f}" y="{h * .2 + 6:.0f}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="17" fill="#6b3fa0">?</text>')
    return _svg(w, h, b, "#f3b26b")


def gambia(w, h):
    b = f'<rect width="{w}" height="{h}" fill="#f4ecd8"/>'
    stripes = [("#ce1126", .0, .3), ("#ffffff", .3, .04), ("#0c1c8c", .34, .2), ("#ffffff", .54, .04), ("#3a7728", .58, .42)]
    for col, y, hh in stripes:
        b += f'<rect y="{h * y:.1f}" width="{w}" height="{h * hh + .5:.1f}" fill="{col}" opacity=".22"/>'
    for i, col in enumerate(["#c0392b", "#2e86c1", "#d4ac0d"]):
        x = w * .12 + i * w * .28
        b += (f'<rect x="{x:.0f}" y="{h * .34:.0f}" width="{w * .2:.0f}" height="{h * .5:.0f}" rx="6" fill="{col}"/>'
              f'<ellipse cx="{x + w * .1:.0f}" cy="{h * .34:.0f}" rx="{w * .1:.0f}" ry="5" fill="#333"/>'
              f'<circle cx="{x + w * .1:.0f}" cy="{h * .55:.0f}" r="10" fill="#f4ecd8"/>')
    b += f'<circle cx="{w * .52:.0f}" cy="{h * .18:.0f}" r="6" fill="#7ab8ff" stroke="#235"/>'
    b += f'<line x1="{w * .52:.0f}" y1="{h * .22:.0f}" x2="{w * .52:.0f}" y2="{h * .3:.0f}" stroke="#235" stroke-width="1.5" stroke-dasharray="2 2"/>'
    return _svg(w, h, b, "#f4ecd8")


def convoy(w, h):
    b = _grad("cv", "#8fc1e3", "#e8f1e0")
    b += f'<rect width="{w}" height="{h}" fill="url(#gcv)"/>'
    b += f'<path d="M0 {h * .55:.0f} Q{w * .5:.0f} {h * .35:.0f} {w} {h * .55:.0f} L{w} {h} L0 {h}Z" fill="#7aa35a"/>'
    b += f'<rect y="{h * .7:.0f}" width="{w}" height="{h * .18:.0f}" fill="#444"/>'
    for i in range(3):
        x = w * .06 + i * w * .3
        b += (f'<rect x="{x:.0f}" y="{h * .58:.0f}" width="{w * .22:.0f}" height="{h * .16:.0f}" rx="4" fill="#1c1c1c"/>'
              f'<rect x="{x + 6:.0f}" y="{h * .6:.0f}" width="{w * .08:.0f}" height="{h * .06:.0f}" fill="#9cc"/>'
              f'<circle cx="{x + 10:.0f}" cy="{h * .76:.0f}" r="5" fill="#000"/><circle cx="{x + w * .22 - 10:.0f}" cy="{h * .76:.0f}" r="5" fill="#000"/>')
    for x, y in [(.3, .3), (.5, .22), (.66, .34), (.82, .26)]:
        b += f'<circle cx="{w * x:.0f}" cy="{h * y:.0f}" r="4" fill="#6b5b4b"/>'
    b += f'<rect x="{w * .58:.0f}" y="{h * .14:.0f}" width="5" height="12" fill="#2f8f4f" transform="rotate(30 {w * .58:.0f} {h * .14:.0f})"/>'
    return _svg(w, h, b, "#8fc1e3")


def doha(w, h):
    b = f'<rect width="{w}" height="{h}" fill="#e9edf2"/>'
    b += f'<rect y="{h * .1:.0f}" width="{w}" height="{h * .26:.0f}" fill="#8d1b3d"/>'
    for i in range(9):
        b += f'<path d="M{w * .05 + i * w * .11:.0f} {h * .36:.0f} l{w * .055:.0f} -{h * .1:.0f} l{w * .055:.0f} {h * .1:.0f}" fill="#fff" opacity=".35"/>'
    b += f'<rect x="{w * .1:.0f}" y="{h * .66:.0f}" width="{w * .8:.0f}" height="{h * .14:.0f}" fill="#4b3a2a"/>'
    for i in range(5):
        x = w * .17 + i * w * .165
        b += (f'<circle cx="{x:.0f}" cy="{h * .5:.0f}" r="9" fill="#5d4a3b"/>'
              f'<rect x="{x - 12:.0f}" y="{h * .56:.0f}" width="24" height="{h * .12:.0f}" rx="5" fill="#2c3e57"/>')
    for i, c in enumerate(["#8d1b3d", "#009edb", "#3c3b6e", "#239f40"]):
        b += f'<rect x="{w * .14 + i * w * .2:.0f}" y="{h * .86:.0f}" width="{w * .12:.0f}" height="{h * .08:.0f}" fill="{c}"/>'
    return _svg(w, h, b, "#e9edf2")


def bitcoin(w, h):
    b = f'<rect width="{w}" height="{h}" fill="#141b26"/>'
    for i in range(1, 4):
        b += f'<line x1="0" y1="{h * i / 4:.0f}" x2="{w}" y2="{h * i / 4:.0f}" stroke="#263244"/>'
    pts = [(0, .18), (.15, .24), (.25, .2), (.38, .38), (.5, .34), (.62, .55), (.72, .5), (.86, .8), (1, .76)]
    b += '<polyline points="' + " ".join(f"{w * x:.0f},{h * y:.0f}" for x, y in pts) + '" fill="none" stroke="#ff4d4d" stroke-width="3"/>'
    b += f'<path d="M{w * .8:.0f} {h * .64:.0f} L{w * .9:.0f} {h * .84:.0f} L{w * .74:.0f} {h * .82:.0f}Z" fill="#ff4d4d"/>'
    b += (f'<circle cx="{w * .2:.0f}" cy="{h * .62:.0f}" r="22" fill="#f7931a"/>'
          f'<text x="{w * .2:.0f}" y="{h * .62 + 9:.0f}" text-anchor="middle" font-family="DejaVu Sans" font-weight="700" font-size="26" fill="#fff">₿</text>')
    return _svg(w, h, b, "#141b26")


def football(w, h):
    b = f'<rect width="{w}" height="{h}" fill="#2f8f3e"/>'
    for i in range(0, int(w), 28):
        b += f'<rect x="{i}" width="14" height="{h}" fill="#2a8238"/>'
    b += f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" fill="none" stroke="#e8f5e9" stroke-width="2"/>'
    b += f'<line x1="{w / 2:.0f}" y1="4" x2="{w / 2:.0f}" y2="{h - 4}" stroke="#e8f5e9" stroke-width="2"/><circle cx="{w / 2:.0f}" cy="{h / 2:.0f}" r="16" fill="none" stroke="#e8f5e9" stroke-width="2"/>'
    b += (f'<rect x="{w * .58:.0f}" y="{h * .14:.0f}" width="{w * .36:.0f}" height="24" rx="3" fill="#111"/>'
          f'<text x="{w * .76:.0f}" y="{h * .14 + 17:.0f}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="14" fill="#fff">CHE 3-0 LIV</text>')
    b += f'<rect x="{w * .12:.0f}" y="{h * .5:.0f}" width="14" height="19" rx="2" fill="#e53935" transform="rotate(-12 {w * .12:.0f} {h * .5:.0f})"/>'
    return _svg(w, h, b, "#2f8f3e")


def f1(w, h):
    b = _grad("f1", "#1b2440", "#e08a3c")
    b += f'<rect width="{w}" height="{h}" fill="url(#gf1)"/>'
    b += f'<rect y="{h * .62:.0f}" width="{w}" height="{h * .38:.0f}" fill="#3b3b3f"/>'
    b += f'<line x1="0" y1="{h * .82:.0f}" x2="{w}" y2="{h * .82:.0f}" stroke="#fff" stroke-dasharray="10 8" stroke-width="2"/>'
    cx, cy = w * .32, h * .68
    b += (f'<path d="M{cx:.0f} {cy:.0f} L{cx + 90:.0f} {cy:.0f} L{cx + 104:.0f} {cy + 10:.0f} L{cx - 10:.0f} {cy + 10:.0f}Z" fill="#1e3a8a"/>'
          f'<rect x="{cx + 30:.0f}" y="{cy - 7:.0f}" width="16" height="8" fill="#e11d48"/>'
          f'<circle cx="{cx + 6:.0f}" cy="{cy + 12:.0f}" r="7" fill="#111"/><circle cx="{cx + 80:.0f}" cy="{cy + 12:.0f}" r="7" fill="#111"/>')
    for i in range(4):
        for j in range(3):
            b += f'<rect x="{w * .78 + i * 7:.0f}" y="{h * .14 + j * 7:.0f}" width="7" height="7" fill="{"#111" if (i + j) % 2 else "#fff"}"/>'
    b += f'<line x1="{w * .78:.0f}" y1="{h * .14:.0f}" x2="{w * .78:.0f}" y2="{h * .5:.0f}" stroke="#ddd" stroke-width="2"/>'
    b += f'<text x="{w * .2:.0f}" y="{h * .38:.0f}" font-family="Inter" font-weight="900" font-size="22" fill="#ffd36b">P1</text>'
    return _svg(w, h, b, "#1b2440")


def cipher(w, h):
    b = f'<rect width="{w}" height="{h}" fill="#0d1b2a"/>'
    for i in range(9):
        y = 6 + i * h / 9
        b += f'<text x="4" y="{y + 6:.0f}" font-family="DejaVu Sans Mono" font-size="8" fill="#1f6f5a">01101001 0110 1110 0101 1100 0011 0101 1010</text>'
    cx, cy = w * .5, h * .58
    b += (f'<path d="M{cx - 14:.0f} {cy - 8:.0f} v-10 a14 14 0 0 1 28 0 v10" fill="none" stroke="#e0e6ee" stroke-width="5"/>'
          f'<rect x="{cx - 22:.0f}" y="{cy - 8:.0f}" width="44" height="32" rx="4" fill="#f2b705"/>'
          f'<path d="M{cx - 4:.0f} {cy - 8:.0f} l6 12 l-7 6 l6 14" fill="none" stroke="#0d1b2a" stroke-width="2.5"/>')
    b += f'<circle cx="{w * .18:.0f}" cy="{h * .5:.0f}" r="13" fill="none" stroke="#5ad1a8" stroke-width="2"/><text x="{w * .18:.0f}" y="{h * .5 + 5:.0f}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="13" fill="#5ad1a8">AI</text>'
    return _svg(w, h, b, "#0d1b2a")


def asteroid(w, h):
    b = f'<rect width="{w}" height="{h}" fill="#05070f"/>'
    for i in range(30):
        b += f'<circle cx="{(i * 53) % w}" cy="{(i * 29) % h}" r="{.6 + (i % 3) * .4:.1f}" fill="#cfd8ff"/>'
    b += f'<circle cx="{w * .88:.0f}" cy="{h * .3:.0f}" r="16" fill="#2f6fb3"/><path d="M{w * .88 - 10:.0f} {h * .26:.0f} q8 6 16 0" fill="none" stroke="#5aa34a" stroke-width="4"/>'
    b += f'<path d="M{w * .05:.0f} {h} Q{w * .1:.0f} {h * .55:.0f} {w * .35:.0f} {h * .6:.0f} Q{w * .55:.0f} {h * .5:.0f} {w * .7:.0f} {h * .7:.0f} Q{w * .8:.0f} {h * .85:.0f} {w * .78:.0f} {h}Z" fill="#7a6a5a"/>'
    for x, y, r in [(.2, .8, 6), (.45, .72, 4), (.6, .88, 5)]:
        b += f'<circle cx="{w * x:.0f}" cy="{h * y:.0f}" r="{r}" fill="#5e5145"/>'
    px, py = w * .42, h * .3
    b += (f'<rect x="{px - 10:.0f}" y="{py - 8:.0f}" width="20" height="16" fill="#d9b44a"/>'
          f'<rect x="{px - 40:.0f}" y="{py - 4:.0f}" width="28" height="8" fill="#3b5ea8"/><rect x="{px + 12:.0f}" y="{py - 4:.0f}" width="28" height="8" fill="#3b5ea8"/>'
          f'<line x1="{px:.0f}" y1="{py + 8:.0f}" x2="{px:.0f}" y2="{h * .56:.0f}" stroke="#ddd" stroke-width="2"/>')
    return _svg(w, h, b, "#05070f")


def sudan(w, h):
    """Night road in West Kordofan: a drone over a burnt-out Land Cruiser and a tea stall."""
    b = _grad("sd", "#1a1630", "#a5583a")
    b += f'<rect width="{w}" height="{h}" fill="url(#gsd)"/>'
    b += f'<rect y="{h * .66:.0f}" width="{w}" height="{h * .34:.0f}" fill="#c8915a"/>'
    b += f'<rect y="{h * .76:.0f}" width="{w}" height="{h * .1:.0f}" fill="#8a6440"/>'
    # wrecked vehicle with smoke
    x = w * .5
    b += (f'<rect x="{x:.0f}" y="{h * .6:.0f}" width="{w * .2:.0f}" height="{h * .16:.0f}" rx="3" fill="#2b2b2b"/>'
          f'<circle cx="{x + 8:.0f}" cy="{h * .78:.0f}" r="5" fill="#111"/><circle cx="{x + w * .2 - 8:.0f}" cy="{h * .78:.0f}" r="5" fill="#111"/>')
    for i, (dx, dy, r) in enumerate([(.06, .5, 9), (.1, .38, 11), (.05, .24, 12)]):
        b += f'<circle cx="{x + w * dx:.0f}" cy="{h * dy:.0f}" r="{r}" fill="#555" opacity="{.75 - i * .15:.2f}"/>'
    b += f'<path d="M{x + w * .07:.0f} {h * .6:.0f} q6 -14 12 0 q4 -9 8 0" fill="#ff8a3d"/>'
    # drone silhouette
    dx, dy = w * .2, h * .2
    b += (f'<path d="M{dx - 22:.0f} {dy:.0f} L{dx + 22:.0f} {dy:.0f} L{dx + 4:.0f} {dy + 5:.0f} L{dx - 4:.0f} {dy + 5:.0f}Z" fill="#0b0b12"/>'
          f'<rect x="{dx - 3:.0f}" y="{dy - 4:.0f}" width="6" height="12" fill="#0b0b12"/>'
          f'<line x1="{dx:.0f}" y1="{dy + 8:.0f}" x2="{x + w * .08:.0f}" y2="{h * .58:.0f}" stroke="#ffd27a" stroke-width="1.5" stroke-dasharray="4 3"/>')
    # tea stall
    b += (f'<rect x="{w * .82:.0f}" y="{h * .56:.0f}" width="{w * .14:.0f}" height="{h * .2:.0f}" fill="#7a3b1e"/>'
          f'<path d="M{w * .8:.0f} {h * .56:.0f} L{w * .98:.0f} {h * .56:.0f} L{w * .89:.0f} {h * .44:.0f}Z" fill="#d6a84a"/>')
    return _svg(w, h, b, "#1a1630")


def uganda(w, h):
    """A bus and a minibus taxi after a head-on crash on a country road."""
    b = _grad("ug", "#9fd0f0", "#e9f3e2")
    b += f'<rect width="{w}" height="{h}" fill="url(#gug)"/>'
    b += f'<path d="M0 {h * .5:.0f} Q{w * .3:.0f} {h * .36:.0f} {w * .6:.0f} {h * .5:.0f} T{w} {h * .46:.0f} L{w} {h} L0 {h}Z" fill="#5f9b45"/>'
    b += f'<rect y="{h * .68:.0f}" width="{w}" height="{h * .22:.0f}" fill="#9a6b45"/>'
    # bus (yellow) from the left, taxi (white/blue chequer) from the right, meeting in the middle
    b += (f'<rect x="{w * .08:.0f}" y="{h * .44:.0f}" width="{w * .42:.0f}" height="{h * .3:.0f}" rx="5" fill="#f2b705"/>'
          + "".join(f'<rect x="{w * .11 + i * w * .07:.0f}" y="{h * .49:.0f}" width="{w * .05:.0f}" height="{h * .09:.0f}" fill="#bfe3f5"/>' for i in range(5))
          + f'<circle cx="{w * .16:.0f}" cy="{h * .76:.0f}" r="7" fill="#111"/><circle cx="{w * .42:.0f}" cy="{h * .76:.0f}" r="7" fill="#111"/>')
    b += (f'<rect x="{w * .5:.0f}" y="{h * .52:.0f}" width="{w * .26:.0f}" height="{h * .22:.0f}" rx="5" fill="#f4f4f4" '
          f'transform="rotate(-10 {w * .5:.0f} {h * .6:.0f})"/>'
          f'<rect x="{w * .5:.0f}" y="{h * .62:.0f}" width="{w * .26:.0f}" height="5" fill="#1f4fa8" transform="rotate(-10 {w * .5:.0f} {h * .6:.0f})"/>'
          f'<circle cx="{w * .7:.0f}" cy="{h * .74:.0f}" r="6" fill="#111"/>')
    b += f'<path d="M{w * .49:.0f} {h * .4:.0f} l4 10 l8 -6 l-2 10 l10 2 l-9 6" fill="none" stroke="#d62828" stroke-width="3"/>'
    return _svg(w, h, b, "#9fd0f0")


def pope(w, h):
    """Paul VI Hall: the stage, an orchestra and rows of guests."""
    b = _grad("pp", "#3a2a1c", "#7b5a3a")
    b += f'<rect width="{w}" height="{h}" fill="url(#gpp)"/>'
    # the hall's curved roof ribs
    for i in range(7):
        b += f'<path d="M{w * i / 6:.0f} 0 Q{w * .5:.0f} {h * .42:.0f} {w - w * i / 6:.0f} 0" fill="none" stroke="#c9a46a" stroke-width="1" opacity=".5"/>'
    b += f'<rect x="{w * .2:.0f}" y="{h * .3:.0f}" width="{w * .6:.0f}" height="{h * .2:.0f}" fill="#e9dcc2"/>'
    b += f'<circle cx="{w * .5:.0f}" cy="{h * .36:.0f}" r="5" fill="#fff"/><rect x="{w * .5 - 5:.0f}" y="{h * .38:.0f}" width="10" height="{h * .11:.0f}" fill="#fff"/>'
    for i in range(9):
        b += f'<circle cx="{w * .25 + i * w * .0625:.0f}" cy="{h * .46:.0f}" r="3" fill="#4a3520"/>'
    for r in range(3):
        for i in range(14):
            b += f'<circle cx="{w * .04 + i * w * .07:.0f}" cy="{h * (.66 + r * .12):.0f}" r="{5 + r}" fill="#1e1610"/>'
    for x, y in [(.12, .2), (.84, .18), (.74, .3)]:
        b += f'<text x="{w * x:.0f}" y="{h * y:.0f}" font-family="DejaVu Sans" font-size="16" fill="#ffd77a">♪</text>'
    return _svg(w, h, b, "#3a2a1c")


SCENES = {f.__name__: f for f in [ukraine, rekodiq, forthood, gaza, tunnel, riyadh, tanker, gambia, convoy, doha,
                                  bitcoin, football, f1, cipher, asteroid, sudan, uganda, pope]}
