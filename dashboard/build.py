"""Build the self-contained AI Tool Explorer HTML.

Usage: python3 dashboard/build.py
Output: dashboard/Jess-Boyd-AI-Tool-Explorer.html (screenshots and fonts inlined as base64)
"""
import base64, io, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import CATEGORIES, TOOLS, PHASES, MILESTONES, PROJECTS, TAKEAWAYS, APPLY, SUPPORT, PROJECT_WEEKS  # noqa

SRC = os.path.join(ROOT, "assets", "journal-screenshots")
FONTS = os.path.join(ROOT, "assets", "fonts")
_cache = {}


def img(name, width=1100, q=72, box=None):
    """Return a base64 JPEG data URI. box = fractional crop (l, t, r, b)."""
    key = (name, width, box)
    if key in _cache:
        return _cache[key]
    path = next(os.path.join(SRC, f) for f in os.listdir(SRC) if os.path.splitext(f)[0] == name)
    im = Image.open(path).convert("RGB")
    if box:
        W, H = im.size
        im = im.crop((int(W * box[0]), int(H * box[1]), int(W * box[2]), int(H * box[3])))
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
    uri = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    _cache[key] = uri
    return uri


def font_css():
    out = []
    for f in sorted(os.listdir(FONTS)):
        if not f.endswith(".woff2"):
            continue
        fam, _, w, _ = f.split("-")
        data = base64.b64encode(open(os.path.join(FONTS, f), "rb").read()).decode()
        out.append(f'@font-face{{font-family:"{fam.title()}";font-weight:{w};font-display:block;'
                   f'src:url(data:font/woff2;base64,{data}) format("woff2")}}')
    return "\n".join(out)


ASTRO = ("w12-astrocade-game", (.402, .085, .662, .918))
# Card thumbnail per tool: (image, crop box, object-position)
THUMBS = {
    "suno": ("w02-suno-coverart", None, "center 30%"),
    "notebooklm": ("w03-notebooklm-tesla-infographic", None, "center top"),
    "openart": ("w04-openart-prompt-images", None, "center"),
    "hedra": ("w05-hedra-obi-penny", None, "center 40%"),
    "elevenlabs": ("w06-elevenlabs-voices", None, "left top"),
    "reclaim": ("w07-reclaim-calendar", None, "left top"),
    "napkin": ("w08-napkin-effects", None, "center"),
    "firefly": ("w09-firefly-dragon-2", None, "center"),
    "meshy": ("w10-meshy-illustration", None, "center 20%"),
    "rosebud": ("w11-rosebud-artversions", None, "center"),
    "astrocade": (ASTRO[0], ASTRO[1], "center 30%"),
    "edge": ("w13-edge-question", None, "left center"),
    "goblin": ("w14-goblin-home", None, "center top"),
    "syv": ("w15-syv-dog-match3", None, "center"),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def figure(name, cap, cls=""):
    return (f'<figure class="shot {cls}"><button class="zoom" data-cap="{esc(cap)}" aria-label="Enlarge: {esc(cap)}">'
            f'<img loading="lazy" src="{img(name)}" alt="{esc(cap)}"></button><figcaption>{esc(cap)}</figcaption></figure>')


def short_name(t):
    return t["name"].replace(" (Summary.com)", "")


def clips(items, lazy_attr="data-src"):
    """Loom players for recordings from the journals. Each has an 'Open in Loom' fallback link."""
    if not items:
        return ""
    out = []
    for label, lid in items:
        out.append(f'''<figure class="clip"><div class="clip-frame"><iframe {lazy_attr}="https://www.loom.com/embed/{lid}?hide_owner=true&hide_share=true&hide_title=true&hideEmbedTopBar=true" title="{esc(label)}" loading="lazy" allow="fullscreen; picture-in-picture" allowfullscreen></iframe></div>
  <figcaption><span>{label}</span><a href="https://www.loom.com/share/{lid}" target="_blank" rel="noopener">Open in Loom ↗</a></figcaption></figure>''')
    return f'<div class="clips"><h4>Watch what I made</h4><div class="clip-grid n{len(items)}">{"".join(out)}</div></div>'


def tool_card(t):
    c = CATEGORIES[t["cat"]]
    fav = '<span class="tag">★ Favorite</span>' if t.get("fav") else ""
    th, box, pos = THUMBS[t["id"]]
    shots = "".join(figure(n, cap) for n, cap in t["imgs"])
    return f'''
<article class="card" id="tool-{t["id"]}" data-cat="{t["cat"]}" style="--cc:{c["color"]};--fg:{c["fg"]};--soft:{c["soft"]}">
  <button class="card-head" aria-expanded="false" aria-controls="d-{t["id"]}">
    <span class="thumb" aria-hidden="true"><img loading="lazy" src="{img(th, 700, 72, box)}" alt="" style="object-position:{pos}"></span>
    <span class="top"><span>Week {t["week"]}</span><span>{t["date"]}</span></span>
    <span class="nm">{short_name(t)}</span>
    <span class="tg">{t["tagline"]}</span>
    <span class="go" aria-hidden="true"></span>
  </button>
  <div class="card-foot"><span class="tag">{c["label"]}</span>{fav}<a class="visit" href="{t["url"]}" target="_blank" rel="noopener">Visit site ↗</a></div>
  <div class="detail" id="d-{t["id"]}" hidden>
    <div class="detail-grid">
      <div class="col-text">
        <p class="what">{t["what"]}</p>
        <h4>What I used it for</h4><p>{t["used"]}</p>
        <div class="pros-cons">
          <div class="pro"><h4>What worked</h4><p>{t["worked"]}</p></div>
          <div class="con"><h4>Where it fell short</h4><p>{t["short"]}</p></div>
        </div>
        <blockquote>{t["lesson"]}</blockquote>
        <p class="best"><b>I'd recommend it for:</b> {t["best"]}</p>
      </div>
      <div class="col-shots">{shots}</div>
    </div>
    {clips(t.get("clips"))}
  </div>
</article>'''


PHASE_COLORS = ["#FFA3E0", "#FFC845", "#C9B6FF", "#A6E8C8"]


def timeline():
    by_week = {t["week"]: t for t in TOOLS}
    items = []
    for w in range(2, 16):
        t = by_week[w]
        c = CATEGORIES[t["cat"]]
        star = ' <span class="tstar" title="Favorite">★</span>' if t.get("fav") else ""
        pw = PROJECT_WEEKS.get(w)
        proj = f'<a class="tproj" href="#{pw[0]}">Project: {pw[1]} ↓</a>' if pw else ""
        items.append(f'''<li class="{"has-proj" if pw else ""}" style="--cc:{c["color"]}"><a href="#tool-{t["id"]}" data-open="{t["id"]}">
  <span class="twk"><i></i>Wk {w}</span><span class="tnm">{short_name(t)}{star}</span><span class="tms">{MILESTONES[w]}</span></a>{proj}</li>''')
    phases = "".join(f'<div class="phase" style="--pc:{PHASE_COLORS[i]}"><span class="pn">0{i+1}</span><span class="pw">{p["weeks"]}</span>'
                     f'<b>{p["title"]}</b><p>{p["text"]}</p></div>' for i, p in enumerate(PHASES))
    return f'<div class="phases">{phases}</div><ol class="tl">{"".join(items)}</ol>'


PROJECT_COLORS = ["#C9B6FF", "#FFC845", "#A6E8C8"]


def project(p, i):
    steps = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in p["steps"])
    table = ""
    if p.get("table"):
        rows = p["table"]
        head = "".join(f"<th>{h}</th>" for h in rows[0])
        body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows[1:])
        table = f'<div class="cmp-wrap"><table class="cmp"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'
    shots = "".join(figure(n, cap) for n, cap in p["imgs"])
    links = " ".join(f'<a href="{u}" target="_blank" rel="noopener">{l} ↗</a>' for l, u in p["links"])
    return f'''
<article class="project" id="{p["id"]}" style="--pc:{PROJECT_COLORS[(i - 1) % 3]}">
  <div class="p-head"><span class="p-num">{i:02d}</span><div><span class="p-wk">{p["weeks"]}</span><h3>{p["title"]}</h3></div></div>
  <div class="p-body">
    <div class="p-text">
      <p class="p-sum">{p["summary"]}</p>
      <ol class="steps">{steps}</ol>
      {table}
      <blockquote>{p["lesson"]}</blockquote>
      <p class="p-links">{links}</p>
    </div>
    <div class="p-gallery g{len(p["imgs"])}">{shots}</div>
  </div>
  {('<div class="p-clips">' + clips(p.get("clips"), "src") + '</div>') if p.get("clips") else ""}
</article>'''


def support():
    items = []
    for x in SUPPORT:
        if x.get("url"):
            link = f'<a class="sp-link" href="{x["url"]}" target="_blank" rel="noopener">Visit site ↗</a>'
        else:
            link = f'<a class="sp-link" href="#tool-{x["ref"]}" data-open="{x["ref"]}">Inside {x["inside"]} ↑</a>'
        items.append(f'<div class="sp"><span class="sp-wk">{x["weeks"]}</span><b>{x["name"]}</b><p>{x["used"]}</p>{link}</div>')
    return ('<div class="support"><h3>Also used along the way</h3><p class="sp-intro">These AI tools didn\'t get their own journal week, '
            'but I used them inside my weekly experiments.</p><div class="sp-grid">' + "".join(items) + '</div></div>')


TK_COLORS = [("#FF5B37", "#fff"), ("#3D5AFE", "#fff"), ("#DDF247", "#141414")]
AP_COLORS = ["#FFA3E0", "#FFC845", "#A6E8C8", "#C9B6FF"]


def build():
    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    filters = '<button class="chip on" data-f="all">All 14</button>' + "".join(
        f'<button class="chip" data-f="{k}" style="--c:{v["color"]}"><i></i>{v["label"]} '
        f'<span>{sum(1 for t in TOOLS if t["cat"] == k)}</span></button>' for k, v in CATEGORIES.items())
    takeaways = "".join(f'<div class="tk" style="--cc:{TK_COLORS[i][0]};--fg:{TK_COLORS[i][1]}"><span class="tk-n">{t["n"]}</span>'
                        f'<h3>{t["title"]}</h3><p>{t["text"]}</p><span class="tk-t">{t["tools"]}</span></div>' for i, t in enumerate(TAKEAWAYS))
    apply = "".join(f'<div class="ap" style="--cc:{AP_COLORS[i]}"><span class="ap-n">{i+1}</span><h4>{a}</h4><p>{b}</p></div>' for i, (a, b) in enumerate(APPLY))
    legend = "".join(f'<span><i style="background:{v["color"]}"></i>{v["label"]}</span>' for v in CATEGORIES.values())
    out = (tpl.replace("{{FONTS}}", font_css())
              .replace("{{FILTERS}}", filters)
              .replace("{{CARDS}}", "".join(tool_card(t) for t in TOOLS))
              .replace("{{SUPPORT}}", support())
              .replace("{{TIMELINE}}", timeline())
              .replace("{{LEGEND}}", legend)
              .replace("{{PROJECTS}}", "".join(project(p, i + 1) for i, p in enumerate(PROJECTS)))
              .replace("{{TAKEAWAYS}}", takeaways)
              .replace("{{APPLY}}", apply)
              .replace("{{IMG_ASTRO}}", img(ASTRO[0], 700, 78, ASTRO[1]))
              .replace("{{IMG_DRAGON}}", img("w09-firefly-dragon-2", 700, 75))
              .replace("{{IMG_DOGS}}", img("w05-hedra-obi-penny", 600, 75)))
    dest = os.path.join(HERE, "Jess-Boyd-AI-Tool-Explorer.html")
    open(dest, "w", encoding="utf-8").write(out)
    print(dest, f"{os.path.getsize(dest)/1e6:.1f} MB")


if __name__ == "__main__":
    build()
