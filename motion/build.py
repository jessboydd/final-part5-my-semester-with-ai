"""Build the motion graphic as a time-driven HTML composition.

Usage: python3 motion/build.py && node motion/render.js
All visuals are Jess Boyd's own journal screenshots. Text comes from the journals.
Every animated element gets an absolute start time (--d); render.js seeks all
CSS animations frame by frame, so the output is deterministic.
"""
import base64, glob, io, os, subprocess, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "dashboard"))
from build import font_css  # noqa: E402  (dashboard/build.py)

SRC = os.path.join(ROOT, "assets", "journal-screenshots")


def img(name, box=None, width=1200, q=92):
    """Return (data URI, aspect ratio). width = about 2x the on-screen width, for a sharp 2x render."""
    path = next(os.path.join(SRC, f) for f in os.listdir(SRC) if os.path.splitext(f)[0] == name)
    im = Image.open(path).convert("RGB")
    if box:
        W, H = im.size
        im = im.crop((int(W * box[0]), int(H * box[1]), int(W * box[2]), int(H * box[3])))
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=q, subsampling=0)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode(), im.width / im.height


I = {
    "suno": img("w02-suno-workspace", width=1100),
    "openart": img("w04-openart-prompt-images", width=1726),
    "obi": img("w05-hedra-obi-penny", box=(0, .265, 1, .98), width=900),  # square crop on both dogs
    "napkin": img("w08-napkin-abovebelow", width=700),
    "d_screen": img("w09-firefly-dragon-1", width=1000),
    "d_mixed": img("w09-firefly-dragon-2", width=1000),
    "d_pencil": img("w09-firefly-dragon-3", width=1000),
    "d_oil": img("w09-firefly-dragon-4", width=1000),
    "linocut": img("w10-meshy-illustration", width=932),
    "model3d": img("w10-meshy-split", box=(.69, .24, .975, .755), width=867),
    "rosebud": img("w11-rosebud-v1", box=(.33, .27, 1, .9), width=1300),
    "astro": img("w12-astrocade-game", box=(.39, .03, .99, .93), width=1924),
    "dog": img("w15-syv-dog", width=600),
    "painting": img("w15-syv-dog-match3", box=(.55, .165, .95, .74), width=918),
}

sys.path.insert(0, os.path.join(ROOT, "dashboard"))
from content import TOOLS as JT, CATEGORIES  # noqa: E402
K = {"create": "kc", "learn": "kl", "organize": "ko", "build": "kb"}
T = {t["id"]: t for t in JT}


def short(t):
    return t["name"].replace(" (Summary.com)", "")


TOOLS = [("Suno", "c"), ("NotebookLM", "l"), ("OpenArt", "c"), ("Hedra", "c"), ("ElevenLabs", "c"), ("Reclaim AI", "o"), ("Napkin AI", "l"),
         ("Adobe Firefly", "c"), ("MeshyAI", "b"), ("Rosebud AI", "b"), ("Astrocade", "b"), ("The Edge AI", "l"), ("Goblin Tools", "o"), ("Share Your View", "b")]
PHASES = [("kc", "Weeks 2–5", "Making things for the first time", -3, 29), ("kl", "Weeks 6–9", "Testing AI against real work", 28, 26),
          ("kb", "Weeks 10–12", "Building and comparing", 58, 20), ("ko", "Weeks 13–15", "AI for everyday life", 82, 21)]


def f(t):
    return f"{t:.2f}s"


def kin(text, t, step=0.06):
    """Kinetic type: words rise out of masks one after another.
    Wrap words in *stars* to sweep a pink highlight across them once they land.
    Use | for a line break. Returns (html, end_time)."""
    out, hl, hl_start = [], False, None
    for tok in text.split(" "):
        if tok == "|":
            out.append("<br>")
            continue
        start_hl = tok.startswith("*")
        end_hl = tok.endswith("*") and len(tok) > 1
        word = tok.strip("*")
        if start_hl:
            hl, hl_start = True, len(out)
        out.append(f'<span class="w"><span style="--d:{f(t)}">{word}</span></span>')
        t += step
        if end_hl and hl:
            seg = " ".join(out[hl_start:])
            out = out[:hl_start] + [f'<span class="hl" style="--d:{f(t + .35)}">{seg}</span>']
            hl = False
    return " ".join(out).replace(" <br> ", "<br>"), t


HD = 62   # tool-card header height
PAD = 12  # tool-card padding


def tc(tid, x, y, w, t, inner, ih, anim="a-r", dx=0, dy=0, z=1, name=None):
    """A screenshot framed in its tool's colored card (same look as the dashboard cards).
    inner = html for the image area; ih = image-area height. Returns (html, card height)."""
    tool = T[tid]
    cat = CATEGORIES[tool["cat"]]["label"]
    pill = f'<span class="pl">{cat}</span>' if w >= 420 else ""
    h = PAD * 2 + HD + ih
    return (f'<div class="pos" style="left:{x}px;top:{y}px;width:{w}px;--dx:{dx}px;--dy:{dy}px;z-index:{z}">'
            f'<div class="tc {K[tool["cat"]]} {anim}" style="--d:{f(t)};--sd:{f(t + .55)}">'
            f'<div class="hd"><span class="wk">Wk {tool["week"]}</span><span class="nm">{name or short(tool)}</span>{pill}</div>'
            f'<div class="im" style="height:{ih:.0f}px">{inner}</div></div></div>'), h


CLIP_FPS = 30


def clip(name, t0):
    """A video clip from motion/clips/<name>.mp4 (Jess's own recordings), shown as an image sequence.
    Frames are extracted once into motion/clips/frames/<name>/ (git-ignored); render.js swaps the
    frame for every rendered frame, so the clip stays in sync with the animation. Returns (html, aspect)."""
    src = os.path.join(HERE, "clips", f"{name}.mp4")
    out = os.path.join(HERE, "clips", "frames", name)
    if not glob.glob(os.path.join(out, "*.jpg")) or os.path.getmtime(src) > os.path.getmtime(out):
        os.makedirs(out, exist_ok=True)
        for old in glob.glob(os.path.join(out, "*.jpg")):
            os.remove(old)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"fps={CLIP_FPS}", "-q:v", "2",
                        os.path.join(out, "%04d.jpg")], check=True)
    frames = sorted(glob.glob(os.path.join(out, "*.jpg")))
    w, h = Image.open(frames[0]).size
    html = (f'<img class="clipseq" src="clips/frames/{name}/0001.jpg" alt="" data-dir="clips/frames/{name}" '
            f'data-n="{len(frames)}" data-t0="{t0:.3f}" data-fps="{CLIP_FPS}">')
    return html, w / h


def shot(tid, key, x, y, w, t, **kw):
    """Tool card holding one screenshot at its exact aspect ratio (no letterboxing, no cropping)."""
    src, ar = I[key]
    return tc(tid, x, y, w, t, f'<img src="{src}" alt="">', (w - PAD * 2) / ar, **kw)


def wipe(t, colors):
    bars = "".join(f'<i style="--c:{c};--d:{f(t + i * .09)}"></i>' for i, c in enumerate(colors))
    return f'<div class="wipe">{bars}</div>'


SW = .66  # scene switch happens this long after a wipe starts (top bar fully covering)


def scene(s, e, cls, inner, cz=1.045, ox="50%", oy="50%"):
    return (f'<div class="scene {cls}" style="--s:{f(s)};--len:{f(e - s)}">'
            f'<div class="cam" style="--cz:{cz};--ox:{ox};--oy:{oy}">{inner}</div></div>')


def chapter_text(S, n, tag, title, sub, disc_t, disc):
    h_title, t = kin(title, S + .45, .07)
    return (f'<div class="left"><span class="tag" style="--d:{f(S + .25)}">{tag}</span>'
            f'<div class="title">{h_title}</div>'
            f'<p class="sub a-up" style="--d:{f(t + .2)}">{sub}</p>'
            f'<div class="disc a-up" style="--d:{f(disc_t)}">{disc}</div></div>')


def build():
    W = [6.3, 12.5, 22.0, 31.7, 42.5, 51.3]      # wipe start times
    X = [w + SW for w in W]                       # scene switch times
    END = 59.5
    body = []

    # ---------- 1. Intro: the 14 week tabs stack up like the dashboard's mobile view ----------
    STEP = 236
    chev = '<svg viewBox="0 0 24 24" width="40" height="40"><path d="M9 5l7 7-7 7" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    tabs = ""
    for i, t_ in enumerate(JT):
        fav = '<span>★ Favorite</span>' if t_.get("fav") else ""
        tabs += (f'<div class="tab {K[t_["cat"]]}" style="top:{i * STEP}px;z-index:{i + 1};--d:{f(.1 + i * .17)}">'
                 f'<div class="r1"><span>Week {t_["week"]}</span><span>{t_["date"]}</span></div><b>{short(t_)}</b>'
                 f'<div class="pls"><span>{CATEGORIES[t_["cat"]]["label"]}</span>{fav}</div><i class="go">{chev}</i></div>')
    stack = f'<div class="stackwrap" style="--o:3.25s"><div class="stack">{tabs}</div></div>'
    eb, _ = kin("Fall 2026 · Development with Digital Innovation", 3.55, .04)
    l1, t = kin("14 weeks", 3.7, .12)
    l2, t = kin("*14 AI tools*", 4.1, .12)
    counts = {k: sum(1 for x in JT if x["cat"] == k) for k in K}
    cats = "".join(f'<span class="cat {K[k]}" style="--d:{f(5.15 + i * .1)}">{CATEGORIES[k]["label"]} <em>{n}</em></span>' for i, (k, n) in enumerate(counts.items()))
    body.append(scene(0, X[0], "", stack +
                      f'<div class="intro"><div class="eb">{eb}</div><h1>{l1}</h1><h1>{l2}</h1>'
                      f'<p class="a-up" style="--d:4.85s">One semester of hands-on experiments, documented in my AI Journal.</p>'
                      f'<div class="cats">{cats}</div></div>', cz=1.03, ox="20%", oy="40%"))
    body.append(wipe(W[0], ["var(--create)", "var(--learn)", "var(--yellow)"]))

    # ---------- 2. Timeline ----------
    S = X[0]
    h2, t = kin("My AI Journal, | week by week", S + .15, .07)
    dots = "".join(f'<div class="tdot k{c}" style="--d:{f(S + .9 + i * .16)};left:{i * 100 / 13:.3f}%"><i></i><b>Wk {i + 2}</b><span>{n}</span></div>' for i, (n, c) in enumerate(TOOLS))
    phases = "".join(f'<div class="phase {k}" style="--d:{f(S + 3.2 + i * .14)};left:{l}%;width:{w}%"><small>{wk}</small>{name}</div>' for i, (k, wk, name, l, w) in enumerate(PHASES))
    body.append(scene(X[0], X[1], "",
                      f'<div class="s2h"><h2>{h2}</h2><p class="a-up" style="--d:{f(t + .15)}">One new tool each week, and a different lesson from each one.</p></div>'
                      f'<div class="pos" style="left:0;top:0;width:1920px;height:1080px;--dx:-50px"><div class="track"><div class="line" style="--d:{f(S + .7)}"></div>{dots}{phases}</div></div>',
                      cz=1.05, ox="50%", oy="70%"))
    body.append(wipe(W[1], ["var(--yellow)", "var(--learn)", "var(--pink)"]))

    # ---------- 3. Chapter 1 ----------
    S = X[1]
    txt = chapter_text(S, 1, "Chapter 1 · Weeks 2–5", "Making things | for the first time",
                       "A pop-punk song, a medieval Cyclops comedy, and my dogs telling a joke.", S + 4.3,
                       '<small>DISCOVERY 01</small><b>Prompting is really creative direction.</b>'
                       '<p><em>“More words didn\'t necessarily mean a better result.</em> I had to get better at explaining what I actually wanted.” — OpenArt, Week 4</p>')
    # OpenArt plays Jess's actual Cyclops video (eye close-up -> poke -> run)
    oa_html, oa_ar = clip("openart-cyclops", S + 1.1)
    # One block: OpenArt on top; Suno + Hedra side by side below at equal height, same total width.
    # Solve for the width BW where the block fills y 110..1000 exactly.
    GAP, TOP, BOT = 26, 110, 1000
    ars = I["suno"][1] + I["obi"][1]
    BW = ((BOT - TOP - 2 * (PAD * 2 + HD) - GAP) * ars + PAD * 4 + 20 + PAD * 2 * ars / oa_ar) / (1 + ars / oa_ar)
    x0 = 860 + (990 - BW) / 2
    c1, h1 = tc("openart", x0, TOP, BW, S + .8, oa_html, (BW - PAD * 2) / oa_ar, dx=-30, dy=0)
    row = TOP + h1 + GAP
    ih = BOT - row - PAD * 2 - HD
    sw = ih * I["suno"][1] + PAD * 2
    hw = ih * I["obi"][1] + PAD * 2
    c2, _ = shot("suno", "suno", x0, row, sw, S + 1.25, anim="a-b", dx=-30, dy=0, z=2)
    c3, _ = shot("hedra", "obi", x0 + BW - hw, row, hw, S + 1.7, anim="a-b", dx=-30, dy=0, z=3)
    cards = c1 + c2 + c3
    body.append(scene(X[1], X[2], "kc", txt + cards, cz=1.05, ox="70%", oy="50%"))
    body.append(wipe(W[2], ["var(--pink)", "var(--create)", "var(--yellow)"]))

    # ---------- 4. Chapter 2 ----------
    S = X[2]
    txt = chapter_text(S, 2, "Chapter 2 · Weeks 6–9", "Testing AI | against real work",
                       "One prompt, four styles in Adobe Firefly. The ones I liked weren't the most polished.", S + 5.0,
                       '<small>DISCOVERY 02</small><b>Generating something isn\'t the same as knowing how to create something good.</b>')
    dg = [("d_oil", "Oil painting", False), ("d_mixed", "Mixed media", True), ("d_screen", "Screen print", True), ("d_pencil", "Colored pencil", False)]
    tiles = ""
    for i, (k, lab, keep) in enumerate(dg):
        over = (f'<div class="badge" style="--d:{f(S + 2.7 + i * .1)}">✓ Less obviously AI</div>' if keep
                else f'<div class="dimmer" style="--d:{f(S + 2.5)}"></div>')
        tiles += f'<div class="dg a-flip" style="--d:{f(S + 1.0 + i * .17)}"><img src="{I[k][0]}" alt="">{over}<div class="label">{lab}</div></div>'
    gw = 990 - PAD * 2
    gh = 2 * ((gw - 12) / 2 / I["d_oil"][1]) + 12
    grid, _ = tc("firefly", 860, 100, 990, S + .7, f'<div class="dgrid">{tiles}</div>', gh, dx=-20, dy=10)
    napkin, _ = shot("napkin", "napkin", 1575, 610, 270, S + 3.7, anim="a-b", dy=-10, z=3)
    stamp = f'<div class="stamp" style="--d:{f(S + 4.3)};left:1215px;top:905px;z-index:4">Lost the nuance</div>'
    body.append(scene(X[2], X[3], "kl", txt + grid + napkin + stamp, cz=1.05, ox="75%", oy="35%"))
    body.append(wipe(W[3], ["var(--yellow)", "var(--build)", "var(--learn)"]))

    # ---------- 5. Chapter 3 ----------
    S = X[3]
    txt = chapter_text(S, 3, "Chapter 3 · Weeks 10–12", "Building and | comparing",
                       "I turned 2D art into 3D and built a playable game, then gave the same prompt to a second tool.", S + 7.4,
                       '<small>DISCOVERY 03</small><b>The best tools let me make changes myself.</b>'
                       '<p><em>“Sometimes it\'s easier to just do something</em> than try to explain to AI what I want it to do.” — Astrocade, Week 12</p>')
    # Part A: inside the MeshyAI card, the linocut morphs into the 3D model (circular reveal), then exits
    lw = 620
    morph_in = (f'<img src="{I["linocut"][0]}" alt=""><div class="label">2D linocut-style art</div>'
                f'<div class="morph" style="--d:{f(S + 2.2)};--cx:50%;--cy:40%;background:#262626">'
                f'<img src="{I["model3d"][0]}" alt="" style="object-fit:contain"><div class="label">3D model</div></div>')
    mc, _ = tc("meshy", 1040, 110, lw, S + .7, morph_in, (lw - PAD * 2) / I["linocut"][1], anim="a-pop", dx=-20, dy=-10)
    morph = f'<div class="part" style="--o:{f(S + 4.4)}">{mc}</div>'
    # Part B: same prompt, two tools; then the camera pushes in on Astrocade's sliders
    rb, _ = shot("rosebud", "rosebud", 860, 120, 620, S + 4.7, anim="a-l", dx=-15)
    aw = 620
    # Astrocade plays Jess's actual gameplay recording (dragon dodging planes, ATC messages, sliders)
    as_html, as_ar = clip("astrocade-gameplay", S + 5.2)
    ah = (aw - PAD * 2) / as_ar
    ring = f'<div class="ringbox" style="--d:{f(S + 6.9)};left:51%;top:13%;width:48%;height:47%"></div>'
    ac, ach = tc("astrocade", 1230, 1000 - (PAD * 2 + HD + ah), aw, S + 5.0, f'{as_html}{ring}', ah, anim="a-b", dx=-10, z=2, name="Astrocade")
    partB = (f'<div class="part" style="--o:{f(S + 6.6)}">{rb}'
             f'<div class="vs" style="--d:{f(S + 5.3)};left:1545px;top:200px">Same<br>prompt</div></div>'
             f'<div class="zoom" style="--d:{f(S + 6.5)};--zs:1.4;--zx:1850px;--zy:1000px">{ac}</div>'
             f'<div class="cap2" style="--d:{f(S + 7.6)};left:990px;top:945px">Built-in sliders: speed, lives, air traffic</div>')
    body.append(scene(X[3], X[4], "kb", txt + morph + partB, cz=1.03, ox="60%", oy="50%"))
    body.append(wipe(W[4], ["var(--build)", "var(--organize)", "var(--mint)"]))

    # ---------- 6. Chapter 4 ----------
    S = X[4]
    txt = chapter_text(S, 4, "Chapter 4 · Weeks 13–15", "AI for | everyday life",
                       "Turning a brain dump into tasks, and using AI to <b>discover</b> art instead of generating it.", S + 4.5,
                       '<p style="margin:0;font-size:24px"><em>“What if we put more thought into how AI could help people with things they struggle with</em> in their everyday lives?” — Goblin Tools, Week 14</p>')
    items = ["Finish my AI journals", "Get the leadership forum polls ready", "Pick up my dog's medicine", "Put up the Christmas tree", "Call my mom to check in"]
    lis = "".join(f'<li><i style="--d:{f(S + 1.6 + i * .32)}"></i><span style="--d:{f(S + 1.6 + i * .32)}">{x}</span></li>' for i, x in enumerate(items))
    todo_in = f'<div class="todo"><h4>Compiler</h4><h3>My brain dump → tasks</h3><ul>{lis}</ul></div>'
    todo, _ = tc("goblin", 860, 140, 470, S + .8, todo_in, 430, dy=-15)
    dsrc, dar = I["dog"]
    psrc, par = I["painting"]
    iw = 460 - PAD * 2
    dh, ph = 220 / dar, iw / par
    syv_in = (f'<div class="syv"><div class="ph a-pop" style="--d:{f(S + 2.3)};width:220px;height:{dh:.0f}px;margin:16px auto 0"><img src="{dsrc}" alt=""></div>'
              f'<div class="down a-up" style="--d:{f(S + 2.9)}">↓ Matched it to ↓</div>'
              f'<div class="ph" style="height:{ph:.0f}px;animation:wipeD 1.1s {f(S + 3.2)} var(--expo) both"><img src="{psrc}" alt=""></div>'
              f'<p class="pcap a-up" style="--d:{f(S + 3.8)}"><b>Dawn—Hunter with Dog</b>, Henri Joseph Harpignies, 1882</p></div>')
    syv, _ = tc("syv", 1385, 110, 460, S + 2.0, syv_in, 16 + dh + 52 + ph + 62, anim="a-b", dy=-20, name="Share Your View")
    body.append(scene(X[4], X[5], "ko", txt + todo + syv, cz=1.05, ox="70%", oy="40%"))
    body.append(wipe(W[5], ["var(--mint)", "var(--pink)", "var(--learn)"]))

    # ---------- 7. Outro ----------
    S = X[5]
    h2, t = kin("Next: as a UX/UI designer, | I'll use AI to…", S + .15, .07)
    bars = "".join(f'<div style="--d:{f(t + .2 + i * .25)};--c:{c}">{x}</div>' for i, (x, c) in enumerate(
        [("Prototype earlier, not just faster", "var(--pink)"), ("Keep the creative direction", "var(--yellow)"), ("Check against the source", "var(--build)"), ("Design for different levels of support", "var(--mint)")]))
    c1, t2 = kin("Generating something isn't the same | as knowing how to | *create something good.*", S + 3.9, .09)
    body.append(scene(X[5], END + 1, "",
                      f'<div class="part" style="--o:{f(S + 3.3)}"><div class="ahead"><h2>{h2}</h2><div class="bars">{bars}</div></div></div>'
                      f'<div class="closing"><p>{c1}</p><div class="sig a-up" style="--d:{f(t2 + .6)}"><b>Jess Boyd</b> · My Semester with AI · Fall 2026</div></div>',
                      cz=1.04, ox="30%", oy="40%"))

    html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    html = html.replace("{{FONTS}}", font_css()).replace("{{BODY}}", "\n".join(body)).replace("{{DUR}}", str(END))
    out = os.path.join(HERE, "motion.html")
    open(out, "w", encoding="utf-8").write(html)
    print(out, f"{os.path.getsize(out)/1e6:.1f} MB, {END}s")


if __name__ == "__main__":
    build()
