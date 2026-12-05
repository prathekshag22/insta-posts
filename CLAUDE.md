# Instagram content studio: rules for Claude

This repo is pratheksha's content studio for Instagram **@pratheksha_g** (tech, AI engineering and developer topics).
Read this whole file before any posting work. Also read `docs/playbook.md` for how to write content and `calendar.md` for what's next.

## Non-negotiable rules
1. **Publish through Claude's Instagram connection.** Use the Metricool connector: brand `pratheksha_g`, blogId `8273777`, timezone `Asia/Calcutta`.
2. **Only genuine, current content.** Every fact, tool, product name, feature and number must be real and available today. Web-search anything that could have changed, and record the source links in `sources.md`. Never invent stats, quotes, features or releases. If you're unsure, leave it out.
3. **Creative, interactive, artistic, with subtle colours.** Use the editorial house style in `docs/playbook.md`. Every post needs a hook, swipe flow, a question for comments and a save CTA.
4. **Design in Figma (default since Dec 2026), keep it minimal.** pratheksha found the busier themes "too much design". Default look: plain warm off-white background, one muted accent, clean type, thin rules, lots of space (see the minimal style in `docs/playbook.md`). Build native 1080x1350 frames with the Figma connector (`use_figma`). Canva is the second choice (its pages come out 3:4 and its exports must be downloaded by hand). Use the in-repo `studio/` renderer only if both are unavailable, and tell pratheksha when that happens.
5. **Must not look AI-generated.** No black-and-neon, glow gradients, glassmorphism, robot/brain stock imagery or emoji-heavy slides.
6. **Host images in this repo** (public raw URLs). Never use third-party image hosts.
7. **Post only on Saturday, Sunday, Tuesday and Thursday** (exception: a daily series she asks for, e.g. the Building OS week from 5 Dec 2026). Pick the hour with Metricool `getBestTimeToPostByNetwork`. Text says "Up next", never "Tomorrow".
8. **Remind pratheksha** the day before a posting day if no approved post is queued. A scheduled task does this check.
9. **Keep a local copy.** Everything Instagram-related (slides, captions, .md files) also goes to `C:\Users\prath\OneDrive\Desktop\Insta-post` on her PC.
10. **Never schedule without her approval of that specific post** (slides + caption + time). Approval for one post doesn't cover the next.

## Hard platform limits (checked Dec 2026)
- **Max 10 slides per carousel through the API** ([Meta docs](https://developers.facebook.com/docs/instagram-platform/content-publishing/), also Metricool's limit). The app allows 20, but scheduled posts fail above 10. `studio/render.sh` refuses more than 10.
- Size: 1080x1350 (4:5 portrait) PNG.
- The caption limit is 2,200 characters. Keep it to 3-5 short paragraphs + 10-15 hashtags.

## Workflow (one post)
1. **Pick the topic.** Take the next item in `calendar.md`, or a topic she sends.
2. **Research.** Web-search the topic and save links to `posts/<YYYY-MM-DD>-<slug>/sources.md`. Prefer official docs, release notes and changelogs.
3. **Outline.** Use the carousel structure in `docs/playbook.md` (hook → context → up to 7 checklist slides → recap/CTA).
4. **Write the slide text.** One idea per slide, 4 items per checklist slide, one short line each. Save it in `posts/<folder>/slides.md`.
5. **Design in Figma.** Create one 1080x1350 frame per slide with `use_figma` (exact slide text, minimal style). Check every frame with screenshots and fix overflow or widows. Export: `await frame.screenshot({scale:1})` inside `use_figma` saves a full-size PNG under `/tmp/claude-tool-results/` (figma.com asset URLs are blocked by the proxy); copy them to `posts/<folder>/slides/slide_NN.png`. Make `preview.png` and check the wording against `slides.md`. Second choice: Canva (pad 3:4 pages to 4:5). Fallback only: `studio/render.sh posts/<folder>`.
6. **Write the caption.** Put it in `posts/<folder>/caption.md` using the caption formula in the playbook.
7. **QA checklist.** Run the "Before you show it" list in the playbook.
8. **Get approval.** Show the preview, the cover, the caption and the proposed time. Wait for an explicit yes.
9. **Publish.** Commit the slides and push. Schedule via Metricool `createScheduledPost` with the `raw.githubusercontent.com/prathekshag22/insta-posts/main/posts/<folder>/slides/slide_NN.png` URLs and alt text for each slide. Set `instagramData.isAiGenerated` to true (she chose to keep the label).
10. **Log it + mirror locally.** Copy the post folder and any changed .md files to pratheksha's PC folder `C:\Users\prath\OneDrive\Desktop\Insta-post` (same layout as this repo) through the device folder tools.
    Also log it: Add the status line + Metricool uuid at the top of `caption.md` and mark it in `calendar.md`.
11. **Fix after scheduling?** Render to new file names (e.g. `slide_03b.png`), because raw URLs are cached. Then `updateScheduledPost` with the full post.

## Repo layout
```
CLAUDE.md                  rules + workflow (this file)
calendar.md                content calendar, backlog and status
docs/playbook.md           voice, carousel structure, design system, caption formula, QA
studio/render.sh           render a post: post.json -> slides/*.png + preview.png
studio/render_html.py      slide HTML templates (house style)
studio/fonts/              Instrument Serif, DM Sans, Caveat (SIL OFL)
studio/templates/          starter post.json
posts/<date>-<slug>/       post.json, caption.md, sources.md, slides/, preview.png
week1/                     older posts (before the studio setup)
```
