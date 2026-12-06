"""Small world map from Natural Earth 1:110m land (public domain) with numbered story pins."""
import json
from pathlib import Path

LAND = Path(__file__).resolve().parent.parent / "data" / "ne_110m_land.json"
LON0, LON1, LAT0, LAT1 = -128.0, 158.0, 60.0, -40.0


def world_map(pins, w, h):
    """pins: list of (number, lon, lat, colour). Returns an inline <svg>."""
    xy = lambda lon, lat: ((lon - LON0) / (LON1 - LON0) * w, (LAT0 - lat) / (LAT0 - LAT1) * h)
    out = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">'
           f'<rect width="{w}" height="{h}" rx="4" fill="#cfe2ec"/>']
    for f in json.loads(LAND.read_text())["features"]:
        g = f["geometry"]
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for poly in polys:
            ring = poly[0]
            if max(p[1] for p in ring) < LAT1:
                continue
            out.append('<polygon points="' + " ".join("%.1f,%.1f" % xy(*p) for p in ring)
                       + '" fill="#e6d8b2" stroke="#8a8470" stroke-width=".5"/>')
    # spread overlapping pins apart
    r = 7.5 if w < 220 else 9
    pos = [list(xy(lon, lat)) for _, lon, lat, _ in pins]
    base = [tuple(p) for p in pos]
    for _ in range(300):
        moved = False
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                d = (dx * dx + dy * dy) ** .5 or .01
                if d < 2 * r + 1:
                    k = (2 * r + 1 - d) / 2
                    ux, uy = (dx / d, dy / d) if d > .01 else (1, 0)
                    pos[i][0] -= ux * k; pos[i][1] -= uy * k; pos[j][0] += ux * k; pos[j][1] += uy * k
                    moved = True
        for p in pos:
            p[0] = min(max(p[0], r + 1), w - r - 1); p[1] = min(max(p[1], r + 1), h - r - 1)
        if not moved:
            break
    for (x0, y0), (x, y) in zip(base, pos):
        out.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="2" fill="#222"/>'
                   f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#222" stroke-width="1"/>')
    for (n, _, _, col), (x, y) in zip(pins, pos):
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
                   f'<text x="{x:.1f}" y="{y + (3.5 if r < 8 else 4.2):.1f}" text-anchor="middle" font-family="Inter" font-size="{10 if r < 8 else 11.5}" '
                   f'font-weight="800" fill="#fff">{n}</text>')
    out.append("</svg>")
    return "".join(out)
