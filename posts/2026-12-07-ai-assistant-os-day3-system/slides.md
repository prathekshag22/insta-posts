# Building OS, Day 3 of 7: What's the shape of the system?
Figma hBlcgMxp1cY3KyeEURLePP, frames os_d3_s01..s08 (9:2, 9:38, 9:97, 9:171, 9:245, 9:313, 9:375, 9:448) at y=12200. Day colour green.
1. Cover: "Draw the system before you code it" + 5 layers (web app, API gateway, services, data, cloud).
2. The high-level architecture (her section 13 diagram, redrawn): user → web app → API gateway → backend → auth / AI / file services → AI provider → tool calling → external APIs; files → object storage; all → database → monitoring & logs.
3. Choose the stack: 12A frontend, 12B backend + senior dev pick (one language end to end).
4. The AI layer (12C) and the data (12D). Infra moved to Day 6.
5. Model the data: 15 tables in 5 groups + "for every table, define" + RAG tables later note.
6. Authentication (15): 10 items + MVP auth path + use a proven provider.
7. Teams and workspaces (16): 8 items + example roles matrix (owner/admin/member/viewer).
8. Day 3 deliverables, senior dev note (workspace_id on every table), question, up next Day 4.
