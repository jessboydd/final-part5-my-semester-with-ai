"""Build the motion graphic as a time-driven HTML composition.

Usage: python3 motion/build.py && node motion/render.js
All visuals are Jess Boyd's own journal screenshots. Text comes from the journals.
"""
import base64, io, os
from PIL import Image
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dashboard"))
from build import font_css  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "assets", "journal-screenshots")


def img(name, box=None, width=1200, q=80):
    path = next(os.path.join(SRC, f) for f in os.listdir(SRC) if os.path.splitext(f)[0] == name)
    im = Image.open(path).convert("RGB")
    if box:
        W, H = im.size
        im = im.crop((int(W * box[0]), int(H * box[1]), int(W * box[2]), int(H * box[3])))
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=q)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


IMAGES = {
    "suno": img("w02-suno-workspace", width=1100),
    "openart": img("w04-openart-prompt-images", width=1300),
    "obi": img("w05-hedra-obi-penny", width=900),
    "napkin": img("w08-napkin-abovebelow", width=1100),
    "d_screen": img("w09-firefly-dragon-1", width=800),
    "d_mixed": img("w09-firefly-dragon-2", width=800),
    "d_pencil": img("w09-firefly-dragon-3", width=800),
    "d_oil": img("w09-firefly-dragon-4", width=800),
    "linocut": img("w10-meshy-illustration", width=900),
    "model3d": img("w10-meshy-split", box=(.69, .24, .975, .755), width=900),
    "rosebud": img("w11-rosebud-v1", box=(.33, .27, 1, .9), width=1100),
    "astro": img("w12-astrocade-game", box=(.39, .03, .99, .93), width=1200),
    "compiler": img("w14-goblin-compiler", width=1000),
    "dog": img("w15-syv-dog", width=700),
    "painting": img("w15-syv-dog-match3", box=(.55, .165, .95, .74), width=1000),
}

TOOLS = [("Suno", "c"), ("NotebookLM", "l"), ("OpenArt", "c"), ("Hedra", "c"), ("ElevenLabs", "c"), ("Reclaim AI", "o"), ("Napkin AI", "l"),
         ("Adobe Firefly", "c"), ("MeshyAI", "b"), ("Rosebud AI", "b"), ("Astrocade", "b"), ("The Edge AI", "l"), ("Goblin Tools", "o"), ("Share Your View", "b")]


def build():
    html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("{{FONTS}}", font_css())
    for k, v in IMAGES.items():
        html = html.replace("{{%s}}" % k, v)
    # Scene 1: tool-name chips flying in
    chips = "".join(f'<span class="chip k{c}" style="--d:{0.9 + i*0.11:.2f}s;--x:{(i%7)*250 - 750}px;--y:{(i//7)*80}px">{n}</span>' for i, (n, c) in enumerate(TOOLS))
    # Scene 2: timeline dots
    dots = "".join(f'<div class="tdot k{c}" style="--d:{5.3 + i*0.2:.2f}s;left:{i*100/13:.3f}%"><i></i><b>Wk {i+2}</b><span>{n}</span></div>' for i, (n, c) in enumerate(TOOLS))
    html = html.replace("{{CHIPS}}", chips).replace("{{DOTS}}", dots)
    out = os.path.join(HERE, "motion.html")
    open(out, "w", encoding="utf-8").write(html)
    print(out, f"{os.path.getsize(out)/1e6:.1f} MB")


if __name__ == "__main__":
    build()
