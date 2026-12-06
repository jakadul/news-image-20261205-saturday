"""Build the page and screenshot it at 1024x1024. Usage: python3 tools/render.py [out.png]

Reports any text box that overflows, any text under 13 px, and where the footer ends (must be <= 1020)."""
import subprocess
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent.parent
html_path = root / "build" / "page.html"
html_path.parent.mkdir(exist_ok=True)
out = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "entry.png"
subprocess.run([sys.executable, str(root / "src" / "build.py"), str(html_path)], check=True)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1024, "height": 1024})
    pg.goto(html_path.as_uri())
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(out))
    print("overflow:", pg.evaluate("""[...document.querySelectorAll('.txt, .txt p, h2, .why, .also, .also li, .kick, .check, .legend, .num, .dek, .tl, .maph')]
        .filter(e => e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1)
        .map(e => e.className + ': ' + e.innerText.slice(0, 50))"""))
    print("small text:", pg.evaluate("""[...document.querySelectorAll('body *')].filter(e => !(e.closest('svg'))
        && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())
        && parseFloat(getComputedStyle(e).fontSize) < 13).map(e => e.tagName + '.' + e.className + ' ' + getComputedStyle(e).fontSize)"""))
    print("footer bottom:", pg.evaluate("document.querySelector('footer').getBoundingClientRect().bottom"))
    b.close()
print("wrote", out)
