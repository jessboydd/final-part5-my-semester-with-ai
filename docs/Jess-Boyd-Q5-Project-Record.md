# My Semester with AI: Project Record (Final Exam Question 5)

**Prepared:** December 7, 2026. **Last updated:** December 8, 2026, after the final video render (all changes through §6, row 29)
**Covers:** the full build conversation (December 5–8, 2026), the GitHub repository and the original assignment text.
**Repository:** https://github.com/jessboydd/final-part5-my-semester-with-ai (public, branch `main`, latest commit: see the repository's main branch; the record was last updated right after video commit `428cc1d`; the local copy matches GitHub, so nothing is left unpushed)

### How to read the status labels

| Label | Meaning |
|---|---|
| ✅ **Complete & tested** | Built, and checked with a test whose result is recorded in this document |
| ☑️ **Complete, not yet verified** | Built, but at least one check is still open (named in the row) |
| 🟡 **Partially complete** | Some parts are done and some are not |
| ⬜ **Incomplete** | Not started, or it's your step to do |

This document only reports what happened in our conversation and what is in the repository. Where something was not tested, it says so.

---

## 1. Assignment Requirements

### 1a. What the three artifacts must collectively show

| Requirement | Status | Where it is covered |
|---|---|---|
| AI tools and technologies explored | ✅ Complete & tested | Dashboard: 14 tool cards. Infographic: "14 AI tools tested" plus 6 compared. Video: 14-week tab intro and timeline |
| Most important things learned about tools | ✅ Complete | Dashboard cards (What worked / Where it fell short / lesson). Infographic: Best at / Fell short for each tool |
| Projects, applications or experiments | ✅ Complete | Dashboard: 3 featured projects. Video: Chapters 1–4 |
| Challenges, failures, discoveries, lessons | ✅ Complete | "Fell short" rows; the video's "Lost the nuance" stamp and dimmed Firefly styles; Discoveries 01–03 |
| How your understanding evolved | ✅ Complete | The four phases (Weeks 2–5, 6–9, 10–12, 13–15) appear in all three artifacts |
| Future application (career / personal) | ✅ Complete | "Looking Ahead" (dashboard), "Where I'll apply it" (infographic), "Next: as a UX/UI designer…" (video) |
| Reflects your actual experiences, not generic text | ☑️ Complete, not yet verified | All content was taken from your 14 journals and hub page. The dashboard's 14 "I'd recommend it for" lines are now **your own wording**. **Your review of the rest of the wording I drafted is still open** (see §9) |

### 1b. Artifact 1: Interactive HTML Dashboard ("My AI Tool Explorer")

| Requirement | Status | Evidence / notes |
|---|---|---|
| One self-contained `.html` that opens in a browser | ✅ Complete & tested | `dashboard/Jess-Boyd-AI-Tool-Explorer.html` (6.8 MB). Images and fonts are embedded; the file loads no external images. It was opened from disk in Chromium with no errors |
| AI Tool Directory: name of each tool | ✅ Complete & tested | 14 tool cards counted on desktop and mobile, plus an "Also used along the way" section with 7 supporting tools (ChatGPT, Google Gemini, UX Pilot, Google Stitch, Nano Banana Pro, Veo 3.1 Fast, MiniMax H3) |
| Clickable link to each tool's website | ☑️ Complete, not yet verified | 14 "Visit site ↗" links on the tool cards, plus 4 on the supporting tools (ChatGPT, Gemini, UX Pilot, Google Stitch). The other 3 supporting tools ran inside Firefly or Hedra, so they link to that tool's card (tested: it opens the card). The 4 supporting-tool web addresses are official sites I supplied; your journal notes don't list them. All use https and open in a new tab (tested). **Not verified:** whether each site loads. This environment's network blocks those sites, so a reachability check returned no response for all 14 |
| Tool overviews: description, what you used it for, and at least one insight | ✅ Complete & tested | Each card has: what it is, what I used it for, what worked, where it fell short, a lesson, and "I'd recommend it for" (your own wording, which replaced my "Best for" lines). Tested by expanding cards: all 14 show the new line |
| Expandable tool details without leaving the page | ✅ Complete & tested | Opening and closing a card, "Expand all" (14 of 14 opened), the category filter (Build & Discover showed 4) and the screenshot lightbox all worked on desktop (1440px) and mobile (390px) |
| Semester timeline | ✅ Complete & tested | 4 phase blocks and 14 week cards. Clicking a week (tested with Goblin Tools) opens that tool's card. Project tags on Weeks 4, 10, 11 and 12 jump to the featured projects (all 4 targets tested), so the timeline now marks tools, discoveries **and** projects |
| At least 2 projects with description and screenshots or links | ☑️ Complete, not yet verified | 3 projects: Dragon Air (Rosebud vs. Astrocade), MeshyAI linocut to 3D model, LEGO Little Learners (Google Stitch + UX Pilot). Each has steps, screenshots and Loom links (5 Loom links in total). **Not verified:** whether the Loom recordings are shared publicly so viewers can open them |
| Key Takeaways (3) | ✅ Complete | 01 "AI is most helpful when I already have a direction." 02 "Generating something isn't the same as knowing how to create something good." 03 "The best tools let me stay in control." |
| Clarity, organization and usability | ✅ Complete & tested | No horizontal scrolling at 390px (scroll width = 390). The grid layout on desktop and stacked cards with a bottom tab bar on mobile were both checked with screenshots |

### 1c. Artifact 2: AI Tool Stack & Learning Infographic

| Requirement | Status | Evidence / notes |
|---|---|---|
| One high-resolution PNG or PDF | ✅ Complete & tested | Both exist. PNG: 3240 × 6270 px (2.5 MB). PDF: 1 page (0.38 MB) |
| At least 6 AI tools | ✅ Complete | Google NotebookLM, OpenArt, Napkin AI, MeshyAI, Astrocade AI, Goblin Tools |
| A specific insight, strength, limitation or lesson for each tool | ✅ Complete | Every tool has "What I made", "Best at" and "Fell short" |
| Meaningful visual elements | ✅ Complete | 4-stage evolution blocks with arrows, color-coded category cards, your screenshots, ✓/✗ markers, 3 lesson blocks, apply strip |
| Clear visual hierarchy | ☑️ Complete, not yet verified | Title → evolution → tool comparison → lessons → apply → closing line. **Your readability check on the final PNG/PDF is still open** |
| Not just logos or a block of text | ✅ Complete | Uses comparison cards and a process arc |

### 1d. Artifact 3: Animated Motion Graphic ("My AI Journey in Motion")

| Requirement | Status | Evidence / notes |
|---|---|---|
| MP4, about 30–60 seconds | ✅ Complete & tested | `motion/Jess-Boyd-AI-Journey-in-Motion.mp4`: **59.5 s**, H.264, 1920×1080, 30 fps, 19.1 MB. Measured with ffprobe. It is 0.5 s under the 60 s limit |
| At least 3 discoveries, milestones or lessons | ✅ Complete | Discovery 01 (prompting is creative direction), Discovery 02 (generating vs. creating), Discovery 03 (the best tools let me make changes myself), plus the Goblin Tools quote in Chapter 4 |
| Actual screenshots and visual evidence | ✅ Complete | Every image comes from your journals: Suno, OpenArt, Hedra, four Firefly dragons, Napkin, MeshyAI linocut and 3D model, Rosebud, Astrocade, your dog photo and the Harpignies match |
| Animated elements | ✅ Complete | Your real OpenArt and Astrocade clips playing inside their cards, kinetic word-by-word type, three-bar color wipes between scenes, continuous camera zoom and drift, cards rising into place, the "Lost the nuance" stamp slam, a circle reveal from linocut to 3D, a zoom into Astrocade's sliders, a checklist ticking off, a highlight sweep |
| Clear narrative progression | ✅ Complete | Intro (14 week tabs) → timeline → Chapters 1–4 by phase → "Next" → closing line |
| Concluding takeaway | ✅ Complete | "Next: as a UX/UI designer, I'll use AI to…" (4 points, matching the dashboard and infographic), then "Generating something isn't the same as knowing how to create something good." |
| Not static slides with basic transitions | ☑️ Complete, not yet verified | Rebuilt twice after your feedback, then refined through Dec 8 (see §6, rows 14–29), including two real video clips from your own recordings. **Your final watch-through is still open** |
| Plays correctly | ☑️ Complete, not yet verified | File properties checked (H.264, yuv420p, BT.709 tags, faststart, 59.5 s). The whole file was decoded with ffmpeg: all 1,785 frames decode with no errors. Still frames from every scene were reviewed. **Your own start-to-finish watch is still open.** No audio track; you said you may add music later |

### 1e. Artifact 4: Loom Walkthrough (3–5 min)

| Requirement | Status | Notes |
|---|---|---|
| Show the dashboard (organization, expanding tools, how others use it) | ⬜ Incomplete | You record this |
| Present the infographic (structure, why, key insights) | ⬜ Incomplete | |
| Play the motion graphic (screenshots, materials, animation) | ⬜ Incomplete | |
| Discuss your AI workflow (primary AI tools used) | ⬜ Incomplete | §5 and §6 can serve as source notes |
| Share one reflection | ⬜ Incomplete | |

### 1f. Submission checklist (from the assignment)

| Item | Status |
|---|---|
| 1. Dashboard `.html` uploaded to the Question 5 section in Notion | ⬜ Incomplete (file is ready) |
| 2. Infographic PNG or PDF uploaded | ⬜ Incomplete (files are ready) |
| 3. Motion graphic MP4 uploaded | ⬜ Incomplete (file is ready) |
| 4. Shareable Loom link | ⬜ Incomplete |
| Three artifacts submitted as three separate files | ⬜ Incomplete. They already exist as three separate files |
| Verify: dashboard opens, expandable sections work, tool links work | 🟡 Partially complete. It opens and expands (tested); link destinations not verified |
| Verify: infographic is readable and has the required information | ☑️ Content complete; your read-through is still open |
| Verify: motion graphic plays and includes actual materials | 🟡 Partially complete. Materials confirmed; full playback not checked |
| Verify: Loom is accessible and shows all three artifacts | ⬜ Incomplete |

---

## 2. Completed Work

### Research and source material
- Read your Notion AI Journal hub page, the summary report, the existing infographic and all 14 weekly journals (Weeks 2–15). I used only read-only Notion tools (fetch, search, file download links) and edited nothing.
- `research/journal-notes.md`: facts and your quotes, week by week, used as the single source for all three artifacts.
- `assets/journal-screenshots/`: the 50 original screenshots from your journal pages, renamed by week and tool (for example `w10-meshy-split`). `assets/web/` holds resized copies.
- Bear With Me was excluded on your instruction.

### Dashboard: AI Tool Explorer
- **Hero:** headline plus a tile grid (Dragon Air title screen, stats, the mixed-media dragon, Obi & Penny). The tiles link into the page.
- **Tool directory:** 14 cards in four category colors (Create, Learn & Think, Organize, Build & Discover).
  - Each card shows: a screenshot preview, week and date, a one-line summary, tags, a ★ for your three favorites (NotebookLM, MeshyAI, Goblin Tools) and "Visit site ↗".
  - Clicking a card opens it across the full row. The details show your full screenshots (never cropped) with a click-to-enlarge lightbox.
- **Filters** by category, plus **Expand all / Collapse all**.
- **"Also used along the way":** 7 supporting tools from your journals, each with the week(s) and how you used it.
  - ChatGPT, Gemini, UX Pilot and Google Stitch link to their sites.
  - Nano Banana Pro, Veo 3.1 Fast (inside Firefly) and MiniMax H3 (inside Hedra) link to that tool's card.
- **"I'd recommend it for":** your own recommendation line on every tool card.
- **Timeline:** the four phases, then 14 week cards with a milestone each. Clicking a week opens that tool. Black "Project" tags on Weeks 4 (LEGO Little Learners), 10 (Linocut → 3D), 11 and 12 (Dragon Air) jump to each project, and the legend explains the tag.
- **Projects:** Dragon Air (with a Rosebud vs. Astrocade comparison table), MeshyAI linocut → 3D, and LEGO Little Learners, each with numbered steps, screenshots and Loom links. Dragon Air also has three embedded Loom players (Rosebud parts 1–2, Astrocade).
- **"Watch what I made":** embedded Loom players on the Suno (2), OpenArt (2) and Hedra (1) cards, loaded only when the card opens, each with an "Open in Loom ↗" fallback.
- **Style:** near-white #F8F8F6 background; no divider lines; soft shadows kept on the nav and cards.
- **Takeaways:** three color blocks and a closing line with a pink highlight.
- **Looking Ahead:** four UX/UI applications.
- **Responsive:**
  - On desktop: a sticky pill nav and a three-column grid.
  - On phones: a floating bottom tab bar and stacked, overlapping cards.

### Infographic: AI Tool Stack & Learning
- Portrait, 1080 px design width, exported at 3× to PNG plus PDF.
- **Header and badge:** "From prompting to directing" with "directing" highlighted, and a "14 AI tools tested" badge.
- **"How my approach evolved":** four phase blocks with your dashboard phase names.
- **"Six tools, compared":** colored cards with a screenshot, "What I made", "Best at" and "Fell short".
- **Lessons and closing:** three lesson blocks (Direction, Judgment, Control), the "Where I'll apply it" strip and the closing line.

### Motion graphic: My AI Journey in Motion (final render, Dec 8)
- 59.5 s, 1080p, 30 fps, no audio, 19.1 MB. Rendered at 2× resolution and scaled down for sharpness.
- **Style:** near-white #F8F8F6 background; cards and graphics sit straight with very light shadows; slanted color wipes between scenes; no top header and no large chapter numbers (the "Chapter N · Weeks" tag carries the numbering).
- **Intro:** the 14 week cards stack up like the dashboard's mobile view while the camera pans from Week 2 to Week 15. The stack slides off, then "14 weeks / 14 AI tools" (no periods) lands with category counts (Create 5, Learn & Think 3, Organize 2, Build & Discover 4).
- **Timeline:** the line draws, the 14 week dots pop in, and the four phase cards drop in.
- **Chapter 1** (Weeks 2–5): one aligned block. The OpenArt card **plays your real Cyclops clip** (eye close-up, her squint, the poke, the run; 8 s). Below it, Suno and Hedra sit side by side at equal height, with the Hedra photo cropped square on Obi and Penny. Then Discovery 01 with your Week 4 OpenArt quote.
- **Chapter 2** (Weeks 6–9): the four Firefly dragons in one Firefly card. Oil painting and Colored pencil dim, and Mixed media and Screen print get "✓ Less obviously AI" badges. Then the Napkin card with the "Lost the nuance" stamp, and Discovery 02.
- **Chapter 3** (Weeks 10–12): the MeshyAI card where the linocut turns into the 3D model. Rosebud vs. Astrocade under "Same prompt"; the Astrocade card **plays your real Dragon Air gameplay** (6.5 s), and the camera zooms in on its Game Settings sliders. Then Discovery 03 with your Week 12 quote.
- **Chapter 4** (Weeks 13–15): the Goblin Tools card with the checklist ticking off ("Finish my AI journals" …), the Share Your View card (dog photo → "Dawn—Hunter with Dog", Henri Joseph Harpignies, 1882), and your Week 14 quote.
- **Outro:** four "I'll use AI to…" bars matching the dashboard and infographic (Prototype earlier, not just faster; Keep the creative direction; Check against the source; Design for different levels of support), then the closing line built word by word with a pink highlight, and your signature line.
- **Clip sources:** `motion/clips/openart-cyclops.mp4` (from AI_Creator_Studio_for_Video_4_Creation_Example.mp4) and `motion/clips/astrocade-gameplay.mp4` (from Astrocade Testing for My Dragon Air AI Game.mp4, 1:10–1:16), both uploaded by you on Dec 7.

### Reproducible build pipeline (in the repo)
- `dashboard/build.py` + `content.py` + `template.html` produce the dashboard.
- `infographic/build.py` + `template.html` + `export.js` produce the PNG and PDF.
- `motion/build.py` + `template.html` + `render.js` produce the MP4. Every frame is rendered deterministically, then encoded with ffmpeg.
- `style-test/` holds the approved style exploration (Options A and B, mobile previews). It is **not** a deliverable.
- Fonts: Outfit and Figtree (SIL Open Font License), embedded in the files.

---

## 3. My Contributions (Jess)

**Role:** you set the direction and creative direction; I built what you directed. Every decision below was yours.

### Ground rules you set
- Ask questions before making decisions; you lead direction, I help with the build.
- Don't stray from the assignment or make things up.
- Don't edit the journals.
- Use only the AI Journals. Bear With Me belongs to a different project.
- Screenshots come from each journal page.
- Audience: potential employers, an executive team or a professional audience, for UX/UI roles.
- Track everything in a GitHub repo, which you created.

### Content decisions
- Build a **new** infographic rather than refine the existing one (option "A").
- Featured projects: **Dragon Air (Rosebud→Astrocade), MeshyAI 2D→3D Voldemort, LEGO Little Learners (UX Pilot)**.
- Takeaways: **Direction / Judgment / Control**.
- Infographic structure: **evolution arc plus tool comparison**; **portrait**, **6 of the strongest tools**; size approved as is.
- Build order: **dashboard first**.
- Links: **tool website links only** (no journal links), and **keep the Loom links**.
- Removed the line "I don't necessarily want AI to make everything easier for me." because it reads like common AI language.
- Code-built motion graphic approved; music possibly added later.
- Asked me to check the dashboard against the assignment, then approved both improvements: **project tags on the timeline** and **the supporting tools**.
- Asked whether the dashboard met the "actual experiences, not generic descriptions" requirement, approved replacing "Best for", and **rewrote all 14 recommendation lines in your own words**.

### Design direction and feedback
- The hero collage was "too jumbled", so it was cleaned up.
- Screenshots were cut off in the video, so they were re-laid out to show in full.
- Asked whether quoted chapter titles were your words; told me to **remove the quotation marks** from labels I wrote.
- Pushed for a more distinctive layout, color and type, and supplied 3 inspiration images. You chose:
  - **light everywhere**
  - a **new bold palette**
  - **big, tight geometric type**
  - **a style test first**
- Approved the palette, asked to see both layout options and the mobile layout, then chose **grid on desktop, stacked on mobile**.
- Made the phase names consistent: **"Match them using the dashboard's phase names"**.
- Background: **stick to the site's background color**, **off-white chapter panels**, and the **same white as the site**.
- Motion feedback, round 1: "feels like PowerPoint slides". You chose **kinetic type, shape wipes, continuous camera**, **punchy and snappy** pacing, and **up to 60 seconds**.
- Motion feedback, round 2: rework the intro to look like the **mobile tab cards**, with the title **after the panning**; screenshots felt low effort, so **put them in the colored tool cards**; **remove the shapes on the title**.

---

## 4. AI Contributions (Claude, via Claude Code)

- **Planning:**
  - Read your journals, hub page and report (read-only) and summarized the material.
  - Asked the clarifying questions and offered options, each with a recommendation.
  - Proposed the motion storyboard.
  - Flagged when a decision was yours, such as wording written in your voice and Loom sharing.
- **Research and extraction:**
  - Pulled facts and verbatim quotes into `research/journal-notes.md`.
  - Downloaded and renamed the 50 journal screenshots.
  - Confirmed the Firefly style mapping and the Harpignies painting match.
- **Writing (all needing your sign-off):**
  - Drafted the tool summaries, milestones, phase names, takeaway phrasing, "Looking Ahead" text, video chapter subtitles and discovery headings.
  - Built all of these from your journals and labeled them as my wording.
- **Design:**
  - Built the style test, the two layout options and the mobile previews.
  - Applied the approved direction to all three pieces: the off-white #F3F1EC background (changed on Dec 7 to a cleaner near-white, #F8F8F6), the category colors (orange-red, cobalt, lime, lilac), Outfit and Figtree.
- **Coding:**
  - Wrote the Python build scripts that embed images and fonts in self-contained HTML.
  - Wrote the dashboard's interactions (expand, filter, expand all, timeline-to-card, lightbox) and its responsive CSS.
  - Wrote the Playwright export for the infographic, and the CSS animation system and frame-by-frame renderer for the video.
- **Debugging and refinement:** see §7 for each issue found and how it was fixed.
- **Requirements review:** checked the dashboard against the assignment text. I flagged that the timeline didn't mark projects and the supporting tools had no entries, and that the "Best for" lines were my generalizations, a few not supported by your journal notes. I then drafted 14 replacement lines for you to refine.
- **Version control:** made 24 commits pushed to `main`, each with a descriptive message.

---

## 5. Prompts Used (your words, verbatim excerpts)

| When | Prompt excerpt | What it changed |
|---|---|---|
| Dec 5, start | "Before making any decisions, ask me questions so we can work through it together. I will be handling direction and creative direction, and you will help me with the build. Do not stray from this assignment or make things up." | Set the working process and roles |
| Dec 5, start | "Do not edit the journals or change anything about them." / "Let's also open a GitHub repo to track everything." | Read-only Notion access; the repo |
| Dec 5 | "Bear With Me is for a different project, not my AI Journals, only look in my AI Journals" / "All Screenshots can be found in each AI Journals page" | Limited sources to the journals |
| Dec 5 | "the audience is potential employer, executive team, or professional audience, applying to UX/UI for development" | UX/UI framing for "Looking Ahead" and the outro |
| Dec 5 | "will [Visit site ↗] on each tool take people to my journal or to the AI site I used" → "No, keep only the tool website links" | No journal links |
| Dec 5 | "I know I don't like 'I don't necessarily want AI to make everything easier for me.' because it is common ai language" / "I think the hero collage could look better and not so jumbled" | Line removed; hero rebuilt as a grid |
| Dec 5 | "Portrait like my existing one, include 6 of the strongest tools" | Infographic format and scope |
| Dec 5 | "Move the timeline down a little… some images or screenshots are cut off on the comparisons or subject" | Full-image layouts in the video |
| Dec 5 | "Is the white text in quotes chapter titles and things I said?" → "Remove the quotation marks on both" | Only your real quotes keep quotation marks |
| Dec 5 | "I think we could push the design of all the items more for layout, colors, and font to make it more unique. Here is some inspo I liked." | Full visual redesign |
| Dec 5 | "can you show me the mobile layout too?" → "Go with the mix: grid on desktop, stacked on mobile" | Responsive dashboard layout |
| Dec 5 | "Match them using the dashboard's phase names" | Consistent phase names in all three pieces |
| Dec 5 | "Are there still loom options on the html?" | Loom links kept (5 are in the dashboard; confirmed in this review) |
| Dec 5 | "Stick to the color background of the site" / "Yes, make the chapter panels off-white" / "Make the background the same white as the site" | One shared off-white background; the video's color encoding fixed |
| Dec 7 | "it just feels like PowerPoint slides with not a lot of transitions or animation" | Kinetic motion rebuild (draft 2) |
| Dec 7 | "maybe more like the tabs look… like on the mobile view… Also something about the images still feels like very little work was done there for quality" | Tab-stack intro, tool-card frames, sharper rendering (draft 3) |
| Dec 7 | "also remove the shapes on the title slide" | Shapes removed |
| Dec 7 | "For the HTML, did we accomplish everything asked for in this prompt…" → "Yes, do both" | Project tags on the timeline and the "Also used along the way" section |
| Dec 7 | "Do we also accomplish this well or need improvement here? Important: Your dashboard should reflect your actual experiences and findings…" → "Yes, draft all 14 for me to approve" | My draft lines, which you then refined |
| Dec 7 | "Here is how I would refine them" (14 lines), for example: "Creating a fun, personalized gift for someone, like the pop-punk song I made for my husband!" | Your lines now appear exactly as written |

---

## 6. Iterations

| # | Date | Change | Why |
|---|---|---|---|
| 1 | Dec 5 | Repo set up with journal notes and 50 screenshots | Your request to track everything |
| 2 | Dec 5 | Dashboard draft 1 (navy palette from your existing infographic) | First artifact, per your build order |
| 3 | Dec 5 | Dashboard draft 2: hero collage → clean 2×2 grid; "Looking Ahead" intro reworded | Your feedback ("too jumbled"; common AI language) |
| 4 | Dec 5 | Infographic draft 1 (portrait, 6 tools). Judgment lesson reworded so it doesn't repeat the closing line | First version |
| 5 | Dec 5 | Motion draft 1 (50 s) | First version |
| 6 | Dec 5 | Motion: every screenshot shown in full; timeline lowered; my invented "Dragon speed" slider replaced with a highlight on Astrocade's real sliders | Your feedback on cut-off images; the made-up slider broke your "don't make things up" rule |
| 7 | Dec 5 | Quotation marks removed from the chapter and phase titles (video and infographic) | They were my labels, not your words |
| 8 | Dec 5 | Style test: light background, bold color blocks, Outfit + Figtree; Options A and B; mobile previews | Your redesign request and inspiration |
| 9 | Dec 5 | Dashboard redesign: grid on desktop, stacked on mobile | Your choice |
| 10 | Dec 5 | Phase names unified to the dashboard's names | Your instruction |
| 11 | Dec 5 | Infographic redesigned in the new style | Your go-ahead |
| 12 | Dec 5 | Motion redesigned in the new style; chapter panels made off-white; color encoding fixed so the background matches #F3F1EC | Your background instructions |
| 13 | Dec 7 | Motion draft 2 (58.5 s): kinetic type, color wipes, camera motion | "Feels like PowerPoint slides" |
| 14 | Dec 7 | Motion draft 3 (59.5 s): week-tab intro, screenshots in colored tool cards, sharper images and 2× render, title shapes removed | Your intro and image-quality feedback |
| 15 | Dec 7 | This project record written (review only, no project changes) | Your request before final submission |
| 16 | Dec 7 | Dashboard: Project tags on the timeline, plus an "Also used along the way" section with 7 supporting tools | The requirements check showed the timeline didn't mark projects, and the supporting tools from your journals weren't listed |
| 17 | Dec 7 | Dashboard: "Best for" → "I'd recommend it for" with your 14 rewritten lines | The authenticity review found the "Best for" lines were my generalizations, and two (ElevenLabs, Reclaim AI) went beyond your journal notes |
| 18 | Dec 7 | Tool Directory intro changed from "Every description comes from my own testing, not marketing copy…" to "Each card starts with what the tool does, then what I used it for, what worked, where it fell short, and what I learned from my own testing." | The old line overclaimed: each card's "what it is" line is a neutral product description, not from your testing. You chose option A |
| 19 | Dec 7 | Background changed from warm off-white #F3F1EC to near-white #F8F8F6 in all three pieces; warm grays neutralized | Your request for a slightly more white look; you approved the result |
| 20 | Dec 7 | Accuracy fixes: Takeaway 02 ("My own judgment is what caught them"; Firefly "didn't always keep the style"); Astrocade "art and music I preferred"; LEGO visual-references cause corrected; MeshyAI quote completed; infographic Judgment line; video badge "Less obviously AI" (no quotation marks) and checklist "Finish my AI journals" | The accuracy audit against your journals found these lines overstated or misquoted them; you approved fixes 1–7 and 11, kept Rosebud in Takeaway 01 and the course name as is |
| 21 | Dec 7 | Video: removed all drop shadows; every card and stamp now sits straight (no tilted cards, no rotation in entrance animations); the slanted wipe bars between scenes were kept at your request | Your request: no drop shadows, no off-angled image cards or graphics |
| 22 | Dec 7 | Infographic Weeks 6–9 text changed to "Polished output still missed important details."; the four "how I'll use AI" titles now match the dashboard word for word in all three pieces (the video now shows all four); very light soft shadows added back to the video's cards, discovery box, stamp, and tabs | Consistency check after the edits; you approved fixes 1 and 2, kept the dashboard shadows, and asked for very light shadows in the video |
| 23 | Dec 7 | Video: removed the "Jess Boyd · My Semester with AI · Fall 2026" header from the top of every scene; the signature stays on the closing frame | Your request |
| 24 | Dec 7 | Video: removed the large 01–04 chapter numbers; the "Chapter N · Weeks" tag still carries the numbering | You found the big numbers odd; they repeated the chapter tag and were cropped at the bottom edge |
| 25 | Dec 7 | Dashboard: removed the divider lines under the header, above each section heading, and above the footer (comparison-table row lines and outlined chips/buttons kept) | Your request |
| 26 | Dec 7 | Infographic: removed the divider lines under the header and above the footer | Your request, so all three pieces match |
| 27 | Dec 7 | Dashboard: "Watch what I made" Loom players added from your journals: Suno (2 favorite results), OpenArt (first attempt; additional attempts), Hedra (chicken joke with Obi and Penny), and the Dragon Air project (Rosebud parts 1–2, Astrocade). Each has an Open in Loom fallback; card players load only when the card is opened. **Not verified:** playback, since Loom is blocked from this environment, and the recordings must be shared so anyone with the link can view | Your request to let people see what you actually created |
| 28 | Dec 7 | Video: real clips from your own recordings replace two still screenshots. Chapter 1 OpenArt card plays your Cyclops video (eye close-up, her squint, the poke, the run; 8 s, from AI_Creator_Studio_for_Video_4_Creation_Example.mp4). Chapter 3 Astrocade card plays your Dragon Air gameplay (6.5 s from Astrocade Testing for My Dragon Air AI Game.mp4, 1:10–1:16), with the slider highlight still aligned. Clips stored in motion/clips/; render.js steps them frame by frame in sync with the animation. Suno and Hedra cards left as stills (the video has no audio) | Your request to show what you actually made; you sent the two recordings |
| 29 | Dec 8 | Video: title now "14 weeks / 14 AI tools" without periods. Chapter 1 re-laid out as one aligned block: OpenArt clip on top, Suno and Hedra side by side below at equal height; Hedra photo cropped square on both dogs so it is no longer small in the corner; all three cards drift together | Your feedback: no periods in the title; the Hedra image looked awkward tucked in the corner |

---

## 7. Testing and Validation

### Tests run, with results

| What was tested | How | Result |
|---|---|---|
| Dashboard loads without errors | Headless Chromium, desktop 1440px and mobile 390px (re-run during this review) | ✅ 0 console or page errors |
| Expand / collapse a card | Clicked MeshyAI | ✅ Opens and closes on both sizes |
| Expand all | Clicked "Expand all" | ✅ 14 of 14 opened |
| Category filter | Clicked "Build & Discover" | ✅ 4 cards shown (MeshyAI, Rosebud, Astrocade, Share Your View) |
| Timeline → card | Clicked Week 14 | ✅ Goblin Tools card opened |
| Lightbox | Clicked a Goblin Tools screenshot | ✅ Enlarged view opened |
| Visit-site links: format | Checked all 14 | ✅ All https, all open in a new tab |
| Images embedded | Checked for external sources and broken images | ✅ No external image sources; 0 broken images |
| Mobile horizontal scroll | Measured page width at 390px | ✅ 390 (no sideways scroll) |
| Infographic export | Checked file dimensions and pages | ✅ PNG 3240×6270; PDF 1 page |
| Video file | ffprobe | ✅ H.264, 1920×1080, 30 fps, 59.5 s, yuv420p, BT.709, no audio track |
| Video content | Still frames from every scene, reviewed before each render | ✅ Reviewed for each draft; overlaps fixed (below) |
| Video background color | Measured a pixel in an empty corner | ✅ (242,240,236) vs. the site's (243,241,236): not visibly different |
| Project tags (added Dec 7) | Checked all 4 tag targets, desktop and mobile | ✅ All 4 point to existing projects |
| Supporting tools (added Dec 7) | Counted entries; clicked "Inside Adobe Firefly" | ✅ 7 entries; it opened the Firefly card. No sideways scroll at 390px; 0 errors |
| Recommendation lines (Dec 7) | Expanded all cards, desktop and mobile | ✅ 14 of 14 show "I'd recommend it for:" with your text; 0 errors |
| Repo sync | Compared the local and GitHub `main` | ✅ Both at `88e2a9b` |

### Issues found and how they were resolved

| Issue | Resolution |
|---|---|
| Screenshots cut off in the video (your feedback) | Cards sized to each image's shape; crops corrected (the Astrocade crop originally missed the game) |
| An invented "Dragon speed" slider in the video | Replaced with a highlight on Astrocade's real Game Settings sliders |
| Quotation marks on my own labels | Removed; only real journal quotes keep quotation marks |
| Expanded dashboard card jumped below the next card | Removed the "dense" grid packing |
| Timeline cut off Week 15 | Column sizing fixed; wraps to 7 columns on mobile |
| Infographic export captured only the top 1440 px | Export resizes the viewport to the full page height |
| Uneven card heights, overlapping highlights, a misaligned phase label | Layout fixes in CSS |
| Dragon Air thumbnail showed dark side bars | Tighter crop |
| Video background darker and yellower than the site | Lossless frames plus correct BT.709 color tags |
| Draft 2: discovery card overlapped the big chapter number; a label showed through the 3D reveal; the Astrocade zoom pushed the card off-screen; letters peeked out before animating | Repositioned the number; layering fixed; the zoom anchors on the card's corner; words hidden fully until they animate |
| Draft 3: tab category pills hidden; some cards ran into the progress bar | Tab spacing increased to match mobile; cards resized |
| Your Storyblocks inspiration links couldn't be opened (the site is blocked in this environment) | Asked you which techniques you wanted instead |
| Dashboard timeline didn't mark projects; supporting tools weren't listed | Added Project tags and the "Also used along the way" section |
| "Best for" lines read as generic, and some weren't supported by your journal notes | Replaced with your own 14 "I'd recommend it for" lines |

### Not yet verified

| Item | Why it is open |
|---|---|
| The 14 tool websites load, plus the 4 supporting-tool sites | This environment's network blocks them (no response for any site). **Needs a manual click-through in a normal browser** |
| The 5 Loom links open for viewers | Same network limit, and it depends on each recording's sharing setting |
| Full video playback start to finish | The full file decodes with no errors (1,785 frames) and still frames from every scene were reviewed, but no one has watched it straight through yet. Your final watch-through is pending |
| Your wording sign-off | You said wording was "fine for now, I will look over more deeply" (see §9) |

---

## 8. Project Files and Links

**GitHub (public):** https://github.com/jessboydd/final-part5-my-semester-with-ai
(Your first message gave the name as `jessboyd/…`; the actual account is `jessboydd`.)

### Deliverables: submit these three files

| Artifact | File | Size |
|---|---|---|
| Dashboard | `dashboard/Jess-Boyd-AI-Tool-Explorer.html` | 6.8 MB |
| Infographic | `infographic/Jess-Boyd-AI-Tool-Stack-Infographic.png` (and `.pdf`) | 2.5 MB / 0.38 MB |
| Motion graphic | `motion/Jess-Boyd-AI-Journey-in-Motion.mp4` | 19.1 MB |

### Supporting files

| Path | Purpose |
|---|---|
| `README.md` | Overview, deliverables table, sources, roles |
| `research/journal-notes.md` | Facts and quotes per week from your journals |
| `assets/journal-screenshots/` (50), `assets/web/` (50), `assets/fonts/` | Source images and fonts |
| `dashboard/build.py`, `content.py`, `template.html`, `preview-*.png` | Dashboard source and preview images |
| `infographic/build.py`, `template.html`, `export.js`, `infographic.html` | Infographic source |
| `motion/build.py`, `template.html`, `render.js`, `motion.html` | Motion graphic source |
| `motion/clips/*.mp4` | Your two video clips used in the motion graphic (frames are extracted at build time into the git-ignored `motion/clips/frames/`) |
| `style-test/` | Approved style exploration (not a deliverable) |

### Links inside the dashboard
- **Tool sites:**
  - suno.com
  - notebooklm.google.com
  - openart.ai
  - hedra.com
  - elevenlabs.io/voice-cloning
  - reclaim.ai
  - napkin.ai
  - firefly.adobe.com
  - meshy.ai
  - rosebud.ai
  - astrocade.com
  - summary.com/edge-ai
  - goblin.tools
  - clevelandart.org/digital-innovations/share-your-view
- **Supporting-tool sites ("Also used along the way"):**
  - chatgpt.com
  - gemini.google.com
  - uxpilot.ai
  - stitch.withgoogle.com
  - Nano Banana Pro, Veo 3.1 Fast and MiniMax H3 link to the Adobe Firefly and Hedra cards instead of an outside site.
- **Loom recordings (from your journals):**
  - Rosebud: https://www.loom.com/share/2d3e04a0a3da452bb1b5fa9b1d534557
  - Astrocade: https://www.loom.com/share/1842d88c3cfd4ad6be64a31e12800fb9
  - Meshy: https://www.loom.com/share/141de218bf7f4636b69bbd8c2bfc8d3e
  - Google Stitch: https://www.loom.com/share/d1861531a8a246d3a6742d0f74bac448
  - UX Pilot: https://www.loom.com/share/d1acfd94a1c14da98f11530c5c2c6037
- **Embedded Loom players ("Watch what I made"), each checked against your journals:**
  - Suno favorite results: https://www.loom.com/share/88d3a9dd006a451f843ce77ed86df777 and https://www.loom.com/share/25a71ba5ef4142578448e648f8907dee
  - OpenArt first attempt: https://www.loom.com/share/3caf855497d243a1af44be2a1314a16f
  - OpenArt additional attempts: https://www.loom.com/share/31a48eeaa4e9437ca0969f769f0dbf5c
  - Hedra chicken joke: https://www.loom.com/share/aa9e46231ea54cf7b46d5883ebc197ab
  - Dragon Air in Rosebud, parts 1–2: https://www.loom.com/share/2d3e04a0a3da452bb1b5fa9b1d534557 and https://www.loom.com/share/6e427f34a187488fae3fd2fbe4892d06
  - Dragon Air in Astrocade: https://www.loom.com/share/1842d88c3cfd4ad6be64a31e12800fb9

**Hosted website:** none. No artifact was deployed or hosted. The assignment lists hosting as optional and says it doesn't replace the files.

---

## 9. Remaining To-Do List

### Required for submission (yours)
1. **Record the 3–5 minute Loom walkthrough** covering all five points: the dashboard demo, the infographic, playing the video, your AI workflow and one reflection.
2. **Upload the three files plus the Loom link** to the Question 5 section of your final exam Notion document. Check that Notion accepts the file sizes: the HTML is 6.8 MB and the MP4 is 19.1 MB.

### Verification still needed
3. **Click every "Visit site ↗" link** in a normal browser and confirm each one loads: the 14 tool cards plus the 4 supporting tools (chatgpt.com, gemini.google.com, uxpilot.ai, stitch.withgoogle.com).
4. **Open all 13 Loom recordings in a signed-out or private browser window** (the 5 links plus the 8 embedded players, some overlap) to confirm viewers can watch them. Set each to "anyone with the link can view" in Loom if needed. The embedded players need an internet connection.
5. **Watch the full video** (final render, Dec 8) start to finish and confirm it plays correctly and you're happy with it.
6. **Read through the infographic** at full size to confirm it's readable.

### Content sign-off (wording I drafted in your voice)
7. Review the wording you said you'd "look over more deeply":
   - tool summaries (your "I'd recommend it for" lines are already approved)
   - the supporting-tool descriptions in "Also used along the way"
   - weekly milestones
   - the phase names
   - takeaway headlines
   - "Looking Ahead" text
   - video chapter subtitles and discovery headings ("Prompting is really creative direction.", "The best tools let me make changes myself.")
   - the reworded checklist items in Chapter 4 ("last two" was removed on Dec 7)
8. ~~Confirm the infographic's Judgment lesson~~ Resolved Dec 7: changed to "Polished results can still be incomplete. It still takes human judgment to catch what's missing." with your approval.
9. Confirm you're comfortable presenting the closing line "Generating something isn't the same as knowing how to create something good." as your words. It comes from your hub page's summary report and infographic rather than a weekly journal entry.

### Optional
10. Add music to the video if you want it. You mentioned you may; it currently has no audio.
11. ~~Update the README draft labels~~ Done Dec 7.
