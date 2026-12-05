"""Build the self-contained AI Tool Explorer HTML.

Usage: python3 dashboard/build.py
Output: dashboard/Jess-Boyd-AI-Tool-Explorer.html (all screenshots inlined as base64)
"""
import base64, io, json, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import CATEGORIES, TOOLS, PHASES, MILESTONES, PROJECTS, TAKEAWAYS, APPLY  # noqa

SRC = os.path.join(ROOT, "assets", "journal-screenshots")
_cache = {}


def img(name, width=1100, q=72):
    key = (name, width)
    if key in _cache:
        return _cache[key]
    path = next(os.path.join(SRC, f) for f in os.listdir(SRC) if os.path.splitext(f)[0] == name)
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
    uri = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    _cache[key] = uri
    return uri


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def figure(name, cap, cls=""):
    return (f'<figure class="shot {cls}"><button class="zoom" data-cap="{esc(cap)}" aria-label="Enlarge: {esc(cap)}">'
            f'<img loading="lazy" src="{img(name)}" alt="{esc(cap)}"></button><figcaption>{esc(cap)}</figcaption></figure>')


def tool_card(t):
    c = CATEGORIES[t["cat"]]
    fav = '<span class="fav" title="One of my three favorites">★ Favorite</span>' if t.get("fav") else ""
    initials = "".join(w[0] for w in t["name"].replace("(", "").split()[:2]).upper()
    shots = "".join(figure(n, cap) for n, cap in t["imgs"])
    return f'''
<article class="card" id="tool-{t["id"]}" data-cat="{t["cat"]}" style="--c:{c["color"]};--soft:{c["soft"]}">
  <button class="card-head" aria-expanded="false" aria-controls="d-{t["id"]}">
    <span class="mono" aria-hidden="true">{initials}</span>
    <span class="meta">
      <span class="wk">Week {t["week"]} · {t["date"]}</span>
      <span class="nm">{t["name"]}</span>
      <span class="tg">{t["tagline"]}</span>
    </span>
    <span class="chev" aria-hidden="true"></span>
  </button>
  <div class="card-foot">
    <span class="pill">{c["label"]}</span>{fav}
    <a class="visit" href="{t["url"]}" target="_blank" rel="noopener">Visit site ↗</a>
  </div>
  <div class="detail" id="d-{t["id"]}" hidden>
    <div class="detail-grid">
      <div class="col-text">
        <p class="what">{t["what"]}</p>
        <h4>What I used it for</h4><p>{t["used"]}</p>
        <div class="pros-cons">
          <div class="pro"><h4>✓ What worked</h4><p>{t["worked"]}</p></div>
          <div class="con"><h4>✕ Where it fell short</h4><p>{t["short"]}</p></div>
        </div>
        <blockquote>{t["lesson"]}</blockquote>
        <p class="best"><b>Best for:</b> {t["best"]}</p>
      </div>
      <div class="col-shots">{shots}</div>
    </div>
  </div>
</article>'''


def timeline():
    by_week = {t["week"]: t for t in TOOLS}
    items = []
    for w in range(2, 16):
        t = by_week[w]
        c = CATEGORIES[t["cat"]]
        star = '<span class="tstar" title="Favorite">★</span>' if t.get("fav") else ""
        items.append(f'''<li style="--c:{c["color"]}">
  <a href="#tool-{t["id"]}" data-open="{t["id"]}"><span class="dot"></span>
  <span class="twk">Wk {w}</span><span class="tnm">{t["name"].split(" (")[0].replace(" AI","") if t["id"] in ("syv","edge") else t["name"].split(" (")[0]}{star}</span>
  <span class="tms">{MILESTONES[w]}</span></a></li>''')
    phases = "".join(f'<div class="phase"><span class="pw">{p["weeks"]}</span><b>{p["title"]}</b><p>{p["text"]}</p></div>' for p in PHASES)
    return f'<div class="phases">{phases}</div><ol class="tl">{"".join(items)}</ol>'


def project(p, i):
    steps = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in p["steps"])
    table = ""
    if p.get("table"):
        rows = p["table"]
        head = "".join(f"<th>{h}</th>" for h in rows[0])
        body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows[1:])
        table = f'<table class="cmp"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'
    shots = "".join(figure(n, cap) for n, cap in p["imgs"])
    links = " ".join(f'<a href="{u}" target="_blank" rel="noopener">{l} ↗</a>' for l, u in p["links"])
    return f'''
<article class="project" id="{p["id"]}">
  <div class="p-text">
    <span class="p-num">Project {i:02d}</span>
    <h3>{p["title"]}</h3>
    <span class="p-wk">{p["weeks"]}</span>
    <p>{p["summary"]}</p>
    <ol class="steps">{steps}</ol>
    {table}
    <blockquote>{p["lesson"]}</blockquote>
    <p class="p-links">{links}</p>
  </div>
  <div class="p-gallery g{len(p["imgs"])}">{shots}</div>
</article>'''


def build():
    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    filters = '<button class="chip on" data-f="all">All 14</button>' + "".join(
        f'<button class="chip" data-f="{k}" style="--c:{v["color"]}">{v["label"]} '
        f'<span>{sum(1 for t in TOOLS if t["cat"] == k)}</span></button>' for k, v in CATEGORIES.items())
    takeaways = "".join(f'<div class="tk"><span class="tk-n">{t["n"]}</span><h3>{t["title"]}</h3><p>{t["text"]}</p><span class="tk-t">{t["tools"]}</span></div>' for t in TAKEAWAYS)
    apply = "".join(f'<div class="ap"><h4>{a}</h4><p>{b}</p></div>' for a, b in APPLY)
    hero = [("w11-rosebud-final", "Wk 11", "Dragon Air game", "82% center"),
            ("w09-firefly-dragon-2", "Wk 9", "Firefly art styles", "center"),
            ("w05-hedra-obi-penny", "Wk 5", "Obi & Penny in Hedra", "center"),
            ("w10-meshy-illustration", "Wk 10", "MeshyAI 2D \u2192 3D", "top")]
    hero_imgs = "".join(f'<figure class="tile"><img src="{img(n, 640, 72)}" alt="{c}" style="object-position:{pos}">'
                        f'<figcaption><span>{w}</span> \u00b7 {c}</figcaption></figure>' for n, w, c, pos in hero)
    out = (tpl.replace("{{FILTERS}}", filters)
              .replace("{{CARDS}}", "".join(tool_card(t) for t in TOOLS))
              .replace("{{TIMELINE}}", timeline())
              .replace("{{PROJECTS}}", "".join(project(p, i + 1) for i, p in enumerate(PROJECTS)))
              .replace("{{TAKEAWAYS}}", takeaways)
              .replace("{{APPLY}}", apply)
              .replace("{{HERO_IMGS}}", hero_imgs))
    dest = os.path.join(HERE, "Jess-Boyd-AI-Tool-Explorer.html")
    open(dest, "w", encoding="utf-8").write(out)
    print(dest, f"{os.path.getsize(dest)/1e6:.1f} MB")


if __name__ == "__main__":
    build()
