Status: SCHEDULED Thu 2026-12-31 10:00 IST (approved 12-24), Metricool uuid 5649169693096823019.
Design: Figma MCP call limit was still hit, so rendered from HTML in the same colourful-cards style (/mnt/project-files/carousels/ai-code-review-skills/render). 8 slides. Standalone topic, not part of Offline AI.

AI writes your code. Who reviews it? 👀

If you generate code with an AI assistant every week, these 3 free GitHub skills help you keep the repo in good shape:

1. ponytail-review: checks one change for bugs, security, missing tests and code you don't need. Use it before you commit.
2. ponytail-audit: runs the same checks on the whole repo and ranks what to fix first. Use it when things feel messy.
3. security-audit by Cloudflare: turns your coding agent into a security auditor. Use it before a release.

One honest note: a full security audit takes real time and money (Cloudflare measured about $17 to $51 for a medium repo), so save it for the moments that matter. And always confirm a finding before you fix it. 🔍

Repos: DietrichGebert/ponytail and cloudflare/security-audit-skill

🔖 Save this for your next PR
💬 Do you review the code your AI writes? A) every single line or B) if it runs, it ships
📩 Send it to someone who ships with AI

#AICoding #CodeReview #ClaudeCode #AgentSkills #CodeQuality #AppSec #SecureCoding #OpenSource #GitHub #AIEngineering #SoftwareEngineering #DeveloperTools #Developers #BuildInPublic

## Alt text (one per slide)
1. Cover: "AI writes your code. Who reviews it?" with three skills: ponytail-review checks one change, ponytail-audit checks the whole repo, security-audit hunts for security holes.
2. ponytail-review: reads the diff and the code it touches, checks bugs, security, load, tests and speed, and gives a numbered list of findings. Use it before you commit or open the PR.
3. ponytail-audit: maps how the app works, finds bugs, risks and leftover code, and ranks them. Use it when AI-generated code has piled up or you inherited a messy repo.
4. security-audit by Cloudflare: full audit of a codebase or a lighter branch review, with attack path, impact and fix. Use it before a release or after a big sensitive feature.
5. Read this first: a full audit costs about $17 to $51 and takes about 1 to 2.5 hours for a medium repo, should run in a container, and gives leads, not proof.
6. Setup in Claude Code: two plugin commands for ponytail, and git clone plus copy commands for security-audit.
7. Cheat sheet: ponytail-review for a finished feature or waiting PR, ponytail-audit for a messy repo, security-audit for a branch with user data or a release.
8. Question: Do you review the code your AI writes? A every single line, B if it runs, it ships. Save and send, with both repo links.
