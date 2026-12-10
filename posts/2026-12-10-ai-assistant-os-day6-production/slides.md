# Building OS, Day 6 of 7: Is it ready for real users?
Figma hBlcgMxp1cY3KyeEURLePP, frames os_d6_s01..s09 (14:2, 14:42, 14:112, 14:177, 14:241, 15:2, 15:68, 15:138, 15:196) at y=17000. Day colour teal. 9 slides.
1. Cover: "Make it ready for real users" + 6 numbered areas (environments, deploy pipeline, scale, locked-down app, privacy, billing and cost).
2. Three environments (26): 13 items + dev/staging/prod + rule: secrets manager, separate keys and DB per environment.
3. Ship with a pipeline (27): 10 items + PR → build+tests → staging → production + roll back first + rule: backward-compatible migrations.
4. Plan for more users (28): 10 items + request → queue → worker → notify + rule: thin web server, background workers.
5. Lock down the app (29): 12 items + object-level authorization example (OWASP API1:2023).
(1 and 9 reworked 12-10: cover "What breaks when real users arrive" with 6 failure rows; recap question A/B + send prompt.)
6. Respect their data (31): 10 items + settings page mockup (export, delete conversations, delete account) + rule: delete everywhere.
7. Charge for it (32): 12 items + checkout → provider → webhook → plan unlocked + rule: webhooks set the plan.
8. Watch the meter (33): 9 items + usage bar mockup + rule: provider spend limits and alerts.
9. Day 6 deliverables, senior dev note, question, up next Day 7.
