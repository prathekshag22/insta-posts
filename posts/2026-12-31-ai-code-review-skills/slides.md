# AI code review skills: slide text (8 slides, standalone topic)

## 01
- 3 FREE GITHUB SKILLS
- AI writes your code. Who reviews it?
- ponytail-review
- checks one change
- ponytail-audit
- checks the whole repo
- security-audit
- hunts for security holes
- For developers who ship AI-generated code every week.
- when to use each one

## 02
- SKILL 1
- ponytail-review
- Reviews your latest change like the senior dev who gets paged when it breaks.
- READS
- The diff and the code it touches
- So it can catch a break in a file you never edited.
- CHECKS
- Bugs, security, load, tests, speed
- Plus code that doesn’t need to exist.
- GIVES
- A numbered list of findings
- The problem, the fix, and what happens if you skip.
- USE CASE
- Your assistant just finished a feature. Type /ponytail-review before you commit or open the PR.

## 03
- SKILL 2
- ponytail-audit
- The same checks, but for the whole repo instead of one change.
- MAPS
- How your app works, first
- Entry points, data flow and the load it expects.
- FINDS
- Bugs, risks and leftover code
- Dead code, duplicate helpers, extra dependencies.
- RANKS
- Must fix, should fix, nice to have
- It only reports. Your code stays unchanged.
- USE CASE
- Months of AI-generated code piled up, or you inherited a messy repo. Type /ponytail-audit.
- “fix 2 and 5” works as a reply

## 04
- SKILL 3 · BY CLOUDFLARE
- security-audit
- Turns your coding agent into a security auditor.
- FULL
- “security audit this codebase”
- Splits the repo into units and reviews each one.
- BRANCH
- “security review of this branch”
- Add “against main”. A lighter pass over one change.
- REPORT
- Attack path, impact and fix
- A second, independent check goes over each finding.
- USE CASE
- Before a release, or after a big feature that touches logins, payments or user data.

## 05
- READ THIS FIRST
- A full security audit isn’t a quick check
- COST
- About $17 to $51
- Cloudflare’s range for a medium repo, medium effort.
- TIME
- About 1 to 2.5 hours
- Small repos take 20 to 40 minutes.
- SAFETY
- Run it in a container
- Start the agent outside the repo and give it the path.
- TRUST
- Findings are leads, not proof
- The default audit runs no code. Confirm first.
- it shows the plan and cost before it starts

## 06
- SETUP
- Install them in Claude Code
- ponytail: run one at a time
- /plugin marketplace add DietrichGebert/ponytail
- /plugin install ponytail@ponytail
- security-audit: in your terminal
- mkdir -p ~/src ~/.claude/skills
- cd ~/src
- git clone https://github.com/cloudflare/security-audit-skill
- cd security-audit-skill/skills
- cp -rL security-audit ~/.claude/skills/
- GOOD TO KNOW
- Ponytail also makes your agent write less code in every session. Turn that off with /ponytail off.
- Codex and OpenCode work too. Steps are in each README.

## 07
- CHEAT SHEET
- Which one, when?
- ponytail-review
- Feature just finished
- Every change, before you commit
- ponytail-review
- A PR is waiting
- Paste the PR link after the command
- ponytail-audit
- The repo feels messy
- Once in a while, then fix the top items
- security-audit
- Branch touches user data
- Ask for a review against main
- security-audit
- Release coming up
- Full audit, in a container
- screenshot this one

## 08
- YOUR TURN
- Do you review the code your AI writes?
- A
- Every single line
- B
- If it runs, it ships
- Be honest. Answer A or B in the comments.
- SAVE
- Save this for your next PR
- SEND
- Send it to someone who ships with AI
- github.com/DietrichGebert/ponytail
- github.com/cloudflare/security-audit-skill
