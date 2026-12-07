"""Build the AI Tool Stack & Learning Infographic.

Usage: python3 infographic/build.py   (then: node infographic/export.js)
Writes infographic/infographic.html. Content comes from Jess Boyd's AI Journals (see research/journal-notes.md).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "dashboard"))
from build import img, font_css  # reuse the dashboard's helpers
from content import CATEGORIES

# Simple line icons (24x24, stroke = currentColor)
ICON = {
    "headphones": '<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="7" rx="1.5"/><rect x="17" y="14" width="4" height="7" rx="1.5"/>',
    "film": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 9h18M8 5l2 4M13 5l2 4M18 5l2 4"/>',
    "diagram": '<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-4h12v4"/>',
    "cube": '<path d="M12 2 3 7v10l9 5 9-5V7z"/><path d="M3 7l9 5 9-5M12 12v10"/>',
    "sliders": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3 6 1.5 1.5L7 5M3 12l1.5 1.5L7 11M3 18l1.5 1.5L7 17"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "hand": '<path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V12M11 11V4.5a1.5 1.5 0 0 1 3 0V12M14 11V6.5a1.5 1.5 0 0 1 3 0V15a6 6 0 0 1-6 6h-1a5 5 0 0 1-4.2-2.3L3.5 15a1.5 1.5 0 0 1 2.5-1.6L8 16"/>',
    "check": '<path d="m4 12 5 5L20 6"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
}
def icon(name, size=24, sw=2):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>'

COLORS = {k: v["color"] for k, v in CATEGORIES.items()}
FG = {k: v["fg"] for k, v in CATEGORIES.items()}
CATL = {k: v["label"] for k, v in CATEGORIES.items()}
STAGE_COLORS = ["#FFA3E0", "#FFC845", "#C9B6FF", "#A6E8C8"]
TK_COLORS = [("#FF5B37", "#fff"), ("#3D5AFE", "#fff"), ("#DDF247", "#141414")]
AP_COLORS = ["#FFA3E0", "#FFC845", "#A6E8C8", "#C9B6FF"]

STAGES = [
    ("Weeks 2–5", "Making things for the first time", "Songs, videos, and talking dogs. Results improved when my brief got clearer, not longer."),
    ("Weeks 6–9", "Testing AI against real work", "Voice, scheduling, visuals, and art. Polished output still missed details only I would notice."),
    ("Weeks 10–12", "Building and comparing", "3D models and games. The same prompt in two tools showed how much I value making changes myself."),
    ("Weeks 13–15", "AI for everyday life", "Research, to-do lists, and dinner. The most helpful tools took effort away instead of adding it."),
]

TOOLS = [
    dict(name="Google NotebookLM", wk="Week 3", cat="learn", icon="headphones", fav=True, shot="w03-notebooklm-tesla-infographic", pos="center top",
         made="Four Tesla readings → two Audio Overviews + an infographic",
         best="Turning dense readings into conversations I could listen to while driving",
         short="Sounding convincing isn't the same as being accurate, so I checked it against the readings"),
    dict(name="OpenArt", wk="Week 4", cat="create", icon="film", shot="w04-openart-prompt-images", pos="center",
         made="Directed a 15-second medieval Cyclops comedy",
         best="Capturing a specific visual style once my creative brief was clear",
         short="Never complete control. More words didn't mean a better result"),
    dict(name="Napkin AI", wk="Week 8", cat="learn", icon="diagram", shot="w08-napkin-effects", pos="center",
         made="Leadership article → accountability visuals",
         best="Recognizing structure: when content is a comparison vs. a process",
         short="Random metaphors and lost nuance. Looking different didn't make it better"),
    dict(name="MeshyAI", wk="Week 10", cat="build", icon="cube", fav=True, shot="w10-meshy-model", pos="30% center",
         made="Linocut-style illustration → 3D model split into printable parts",
         best="Turning a flat image into 3D, down to the snake and hands",
         short="Kept adding a human nose. Printable downloads required Pro"),
    dict(name="Astrocade AI", wk="Week 12", cat="build", icon="sliders", shot="w12-astrocade-game", pos="40% center",
         made="Rebuilt my Dragon Air game with the exact Rosebud prompt",
         best="Sliders for speed, lives, and air traffic, with no re-prompting needed",
         short="Slower to generate. Step-by-step mode made only a placeholder"),
    dict(name="Goblin Tools", wk="Week 14", cat="organize", icon="list", fav=True, shot="w14-goblin-compiler", pos="center 20%",
         made="Brain dump → 13 tasks. Fridge ingredients → dinner for two",
         best="Almost no learning curve. Built for the things people struggle with every day",
         short="Doesn't prioritize tasks. Mind what personal info you share"),
]

TAKEAWAYS = [
    ("compass", "Direction", "AI is most helpful when I already have a direction. Prompting is creative direction."),
    ("eye", "Judgment", "Polished results can still be incomplete. It still takes human judgment to catch what's missing."),
    ("hand", "Control", "The best tools let me make changes myself instead of re-explaining to AI."),
]

APPLY = ["Prototype earlier, not just faster", "Keep the creative direction", "Check output against the source", "Design for different levels of support"]


def build():
    stages = "".join(f'''<div class="stage" style="--sc:{STAGE_COLORS[i]}"><span class="sn">0{i+1}</span><span class="sw">{w}</span><b>{q}</b><p>{t}</p></div>''' for i, (w, q, t) in enumerate(STAGES))
    cards = []
    for t in TOOLS:
        fav = '<span class="tag">★ Favorite</span>' if t.get("fav") else ""
        cards.append(f'''
<div class="tool" style="--cc:{COLORS[t["cat"]]};--fg:{FG[t["cat"]]}">
  <div class="thead">
    <div class="thumb"><img src="{img(t["shot"], 700, 80)}" alt=""></div>
    <div class="tmeta"><span class="tm">{t["wk"]}</span><b>{t["name"]}</b><div class="tags"><span class="tag">{CATL[t["cat"]]}</span>{fav}</div></div>
  </div>
  <p class="made">{t["made"]}</p>
  <div class="tbody">
    <p class="row best"><span class="b">{icon("check", 13, 3.2)}</span><span><b>Best at</b>{t["best"]}</span></p>
    <p class="row short"><span class="b">{icon("x", 13, 3.2)}</span><span><b>Fell short</b>{t["short"]}</span></p>
  </div>
</div>''')
    tks = "".join(f'<div class="tk" style="--cc:{TK_COLORS[n][0]};--fg:{TK_COLORS[n][1]}"><div class="tk-top"><span class="tk-n">0{n+1}</span><span class="tki">{icon(i, 24)}</span></div><b>{h}</b><p>{p}</p></div>' for n, (i, h, p) in enumerate(TAKEAWAYS))
    aps = "".join(f'<li style="--cc:{AP_COLORS[n]}"><i>{n+1}</i>{a}</li>' for n, a in enumerate(APPLY))
    html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    html = (html.replace("{{FONTS}}", font_css()).replace("{{STAGES}}", stages).replace("{{TOOLS}}", "".join(cards))
                .replace("{{TAKEAWAYS}}", tks).replace("{{APPLY}}", aps))
    out = os.path.join(HERE, "infographic.html")
    open(out, "w", encoding="utf-8").write(html)
    print(out)


if __name__ == "__main__":
    build()
