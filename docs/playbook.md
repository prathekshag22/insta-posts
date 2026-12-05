# Content playbook

## Who it's for
Developers, AI engineers and tech-curious builders. Tone: a senior engineer explaining to a smart friend. Practical, specific and calm. Avoid hype words ("revolutionary", "game-changer", "10x") and filler ("In today's fast-paced world").

## Content pillars (rotate them)
1. **Build checklists:** how to build X properly (current series).
2. **Explainers:** how a concept works, with one diagram.
3. **Tool tours:** a real platform or tool, what's actually in it today (e.g. Azure AI Foundry).
4. **Mistakes and fixes:** "5 things that break in production".
5. **Comparisons:** X vs Y, when to use each (only with verified facts).

## Carousel structure (max 10 slides)
1. **Hook cover:** a promise or tension in under 8 words, plus one small illustration. Pass the scroll-stop test: would a developer stop for this?
2. **Context:** a "big picture" diagram, or "is this right for you" (gain vs trade).
3-9. **Checklist slides:** up to 7. Numbered, one theme each, 4 items, each a bold short title + one line.
10. **Recap + CTA:** recap of every theme, "Save this for your next build", a share prompt and "Up next: ...".

Use **interaction cues**: small handwritten notes ("start here", "the one people skip", "non-negotiable"), swipe arrows, a question in the caption, and a recap made for screenshots.

## Design source
The default is **Figma, in the minimal style** (pratheksha, Dec 2026, after finding the riso and Canva looks "too much design"). Minimal style: background `#F7F5F0`, ink `#1E1E1C`, muted text `#66655F`, one accent `#3F5E55`, Instrument Sans, small uppercase section label + `NN/10` page number, thin rules between items, handle bottom-left, "Swipe →" bottom-right, no illustrations or icons. Reference file: Figma `hBlcgMxp1cY3KyeEURLePP` (post 5). Canva is the second choice. The systems below are the in-repo fallback templates.

**Colourful architecture style (pratheksha's pick, Dec 2026, after calling minimal "dull"):** soft coloured boxes with a matching darker border, a small uppercase category label, numbered badges on arrows, and a colour legend. Colour = component type: blue `#3A6EA5`/`#E4EEFA`, green `#2F7A55`/`#E3F1E8`, coral `#C0583F`/`#FBE6DF`, violet `#6B52B0`/`#ECE7F8`, amber `#A8741A`/`#FBF0D9`, on `#FBF9F4`. Colourful, never neon. Reference: Figma `hBlcgMxp1cY3KyeEURLePP` frames `p6v2_slide_1/2`. Ask her which style she wants before designing a new post.

## Fallback design system: editorial (`render_html.py`)
- **Background:** warm paper `#F3EDE3` with light grain. Ink `#2A2825`, muted text `#5E584F`.
- **Accents (muted, one per slide, rotating):** sage `#A9B79C`, clay `#D49A7A`, dusty blue `#9DB0C2`, ochre `#DDBB7B`, rose `#D8AFA6`. Darker text versions are in `studio/render_html.py`.
- **Type:** Instrument Serif for headlines (one *italic accent word*), DM Sans for body, Caveat for handwritten notes. No more than 3 fonts.
- **Art:** soft organic blobs, thin hand-drawn ink lines, large italic slide numbers, hand-drawn checkboxes, line-drawn objects (windows, laptops, chat bubbles).
- **Second fallback theme:** `riso` (`render_riso.py`, set `"theme": "riso"`), a Swiss-grid risograph look with muted cobalt, coral and mustard, halftone dots and mono labels.
- **Banned (any tool, Canva included):** neon, glows, dark mode, gradient text, glass cards, 3D renders, robot or brain imagery, and other brands' logos or UI.

## Caption formula
```
Hook line (question or tension) + 1 emoji
2-3 lines: what's inside and who it's for
1 line: the sharpest insight from the post + 1 emoji

🔖 Save this for <use>
💬 <specific question to the reader>
➡️ Up next: <next topic>

10-15 hashtags: 3-4 broad (#AIEngineering #GenerativeAI), 6-8 niche (#LocalAI #RAG), 2-3 community (#Developers #BuildInPublic)
```

## Before you show it (QA)
- [ ] 10 slides or fewer, each 1080x1350, nothing overflowing or overlapping (check `preview.png`).
- [ ] Every claim is backed by a link in `sources.md`, and versions and product names are current.
- [ ] No "Tomorrow"/"today" on slides. Use "Up next".
- [ ] Handle on every slide, page counter correct, last slide says "save for later".
- [ ] Caption has a hook, a question, a save CTA and hashtags, and is under 2,200 characters.
- [ ] One alt-text line per slide, ready for Metricool `mediaAltText`.
- [ ] The posting date is a Sat/Sun/Tue/Thu, at Metricool's best hour.

## After it's live
- Two days later, check its saves, shares, reach and comments in Metricool analytics. Note them in `calendar.md`.
- Each month, look for the pillar, hook style and slide count with the most saves, and do more of that.
- Answer comments in the first hour when possible. Good questions become future posts (add them to the backlog).
