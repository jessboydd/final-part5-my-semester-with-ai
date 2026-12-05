"""Style test for the redesign: light canvas, bold color blocks, Outfit + Figtree.

Usage: python3 style-test/build.py  -> style-test/style-test.html
Real content from dashboard/content.py; images are journal screenshots.
"""
import base64, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "dashboard"))
from build import img  # noqa
from content import TOOLS  # noqa
import io
from PIL import Image
SRC = os.path.join(ROOT, "assets", "journal-screenshots")


def crop(name, box, width=900, q=80):
    path = next(os.path.join(SRC, f) for f in os.listdir(SRC) if os.path.splitext(f)[0] == name)
    im = Image.open(path).convert("RGB")
    W, H = im.size
    im = im.crop((int(W * box[0]), int(H * box[1]), int(W * box[2]), int(H * box[3])))
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=q)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

FONTS = os.path.join(ROOT, "assets", "fonts")


def font_css():
    out = []
    for f in sorted(os.listdir(FONTS)):
        fam, _, w, _ = f.split("-")
        data = base64.b64encode(open(os.path.join(FONTS, f), "rb").read()).decode()
        out.append(f'@font-face{{font-family:"{fam.title()}";font-weight:{w};font-display:block;src:url(data:font/woff2;base64,{data}) format("woff2")}}')
    return "\n".join(out)


CAT = {  # bg, text, label
    "create": ("#FF5B37", "#fff", "Create"),
    "learn": ("#3D5AFE", "#fff", "Learn & Think"),
    "organize": ("#DDF247", "#141414", "Organize"),
    "build": ("#C9B6FF", "#141414", "Build & Discover"),
}
T = {t["id"]: t for t in TOOLS}


def stack_card(t, i):
    bg, fg, lab = CAT[t["cat"]]
    fav = '<span class="tag">★ Favorite</span>' if t.get("fav") else ""
    return f'''<article class="sc" style="--cc:{bg};--fg:{fg};z-index:{i}">
  <div class="sc-top"><span class="wk">Week {t["week"]}</span><span class="dt">{t["date"]}</span></div>
  <h3>{t["name"].replace(" (Summary.com)", "")}</h3>
  <div class="sc-row"><span class="tag">{lab}</span>{fav}<span class="go">→</span></div>
</article>'''


GRID_IMG = {"notebooklm": ("w03-notebooklm-tesla-infographic", "center top"), "firefly": ("w09-firefly-dragon-2", "center"),
            "goblin": ("w14-goblin-compiler", "center top"), "meshy": ("w10-meshy-illustration", "center 20%"),
            "astrocade": ("ASTRO", "center 30%"), "hedra": ("w05-hedra-obi-penny", "center 40%")}


def grid_card(t):
    bg, fg, lab = CAT[t["cat"]]
    fav = '<span class="tag">★ Favorite</span>' if t.get("fav") else ""
    name, pos = GRID_IMG[t["id"]]
    src = crop("w12-astrocade-game", (.402, .085, .662, .918), 700) if name == "ASTRO" else img(name, 700)
    return f'''<article class="gc" style="--cc:{bg};--fg:{fg}">
  <div class="gc-img"><img src="{src}" style="object-position:{pos}" alt=""></div>
  <div class="sc-top"><span>Week {t["week"]}</span><span>{t["date"]}</span></div>
  <h3>{t["name"].replace(" (Summary.com)", "")}</h3>
  <p>{t["tagline"]}</p>
  <div class="sc-row"><span class="tag">{lab}</span>{fav}<span class="go">→</span></div>
</article>'''


def build():
    stack = "".join(stack_card(T[k], i) for i, k in enumerate(["notebooklm", "firefly", "goblin", "meshy", "astrocade"]))
    o = T["meshy"]
    open_card = f'''<article class="open">
  <div class="open-head" style="--cc:{CAT['build'][0]}">
    <div><span class="wk">Week 10 · {o["date"]}</span><h3>{o["name"]}</h3><p>{o["tagline"]}</p></div>
    <div class="open-tags"><span class="tag dark">★ Favorite</span><span class="tag dark">Build &amp; Discover</span><a class="visit" href="{o["url"]}">Visit site ↗</a></div>
  </div>
  <div class="open-body">
    <div class="ob-text">
      <h4>What I used it for</h4><p>{o["used"]}</p>
    </div>
    <div class="pc"><div class="pro"><h4>What worked</h4><p>{o["worked"]}</p></div><div class="con"><h4>Where it fell short</h4><p>{o["short"]}</p></div></div>
    <div class="ob-img"><img src="{crop('w10-meshy-split', (.69, .24, .975, .755))}" alt="MeshyAI 3D model split into parts"></div>
  </div>
</article>'''
    html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    html = (html.replace("{{FONTS}}", font_css()).replace("{{STACK}}", stack).replace("{{GRID}}", "".join(grid_card(T[k]) for k in ["notebooklm", "hedra", "firefly", "meshy", "astrocade", "goblin"])).replace("{{OPEN}}", open_card)
                .replace("{{IMG_ROSEBUD}}", crop("w12-astrocade-game", (.402, .085, .662, .918), 700))
                .replace("{{IMG_DRAGON}}", img("w09-firefly-dragon-2", 700))
                .replace("{{IMG_DOGS}}", img("w05-hedra-obi-penny", 600)))
    out = os.path.join(HERE, "style-test.html")
    open(out, "w", encoding="utf-8").write(html)
    print(out)


if __name__ == "__main__":
    build()
