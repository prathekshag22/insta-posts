# Sources: AI code review skills (checked 2026-12-24)

- Ponytail README (commands, install, active every session, `/ponytail off`, supported agents; MIT, v5.4.0 on npm 2026-12-12): https://github.com/DietrichGebert/ponytail
- ponytail-review skill (reads connected code, checks, four-part numbered findings, changes no code): https://github.com/DietrichGebert/ponytail/blob/master/skills/ponytail-review/SKILL.md
- ponytail-audit skill (maps first, ranks must/should/nice to have, "fix 2 and 5", changes no code): https://github.com/DietrichGebert/ponytail/blob/master/skills/ponytail-audit/SKILL.md
- Cloudflare security-audit README (MIT, last commit 2026-12-17; prompts, container advice, start the agent outside the repo, 1-2.5 h and $17-51 for a medium repo at medium effort, 20-40 min for a small one, findings are leads, second check, install): https://github.com/cloudflare/security-audit-skill
- Cloudflare's background post, linked from that README: https://blog.cloudflare.com/build-your-own-vulnerability-harness

Left out on purpose: Ponytail's own benchmark numbers (self-reported) and GitHub star counts (change daily).
The security-audit clone and copy steps were run on 2026-12-24 and work (into a test folder). The ponytail plugin commands are copied from its README, not run.
