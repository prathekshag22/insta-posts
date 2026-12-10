# Building OS Day 7 (rose #A84A6E / #F7E3EB) - 10 slides, Figma frames 17:2..18:297 at y=18600

01 Cover. Pill LAUNCH WEEK. "Test it like a user who wants it to fail". Sub: Six tests to run before launch, then how to keep it healthy after. Number 2 is the one most demos never try. Rows: Ask it something vague / Hide an instruction in a PDF / Cut the network mid-answer / Send 100 users at once / Check what one chat costs / Watch it for a week after
02 Test the app. 34 Frontend testing (Components, Responsive layouts, Form validation, Interactions, Accessibility, Browsers, Mobile, UI regressions). 35 Backend testing (API endpoints, Authentication, Authorization, Database, File uploads, Error handling, Rate limits, Integrations). Run these on every pull request, in your Day 6 pipeline.
03 Test the AI itself. 36 AI quality testing (12 items). Start a small eval set with: Real user questions, Vague ones, Hidden instructions, Very long chats, Questions it should refuse. Rule: Re-run the same eval set every time you change the prompt, the model or the retrieval.
04 Test it under load. 37 Performance testing (9 items). Numbers to watch: Time to first token, Full answer time, Error rate, Slowest 5% of requests. Rule: Time to first token is the wait people actually feel. A long answer that starts fast feels quick.
05 Watch it in production. 38 Application monitoring (8). 39 AI monitoring (9). Rule: Alert on cost and error rate, not just uptime.
06 Before you press deploy. 40 Pre-launch checklist (14). Rule: Write the rollback plan before launch day, and test it once. Not during the incident.
07 Launch, then listen. 41 Launch day (10). 42 The weeks after (12 chips).
08 The MVP roadmap. Planning, UX/UI, Foundation, Authentication, AI integration, Conversations, Knowledge base, Cloud deployment, QA, Launch. Caveat: durations depend on scope, team and integrations.
09 What you have at the end. Product / Design / Development / Cloud & Ops / Launch deliverables.
10 Every layer matters. Series complete 7 of 7. Layer chain. Principle. Q: What should the next series be? A) AI agents B) Offline AI on your own device.
