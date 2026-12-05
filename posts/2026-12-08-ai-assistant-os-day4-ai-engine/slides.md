# Building OS, Day 4 of 7: How does the AI work?
Figma hBlcgMxp1cY3KyeEURLePP, frames os_d4_s01..s08 (10:2, 10:43, 10:101, 10:165, 10:227, 10:286, 10:354, 10:428) at y=13800. Day colour coral.
1. Cover: "What happens after you hit send" + 6-step request lifecycle.
2. Connect the model (17): 12 items + senior dev rule (wrap the provider) + errors to handle (429, overloaded, timeouts, context too long, invalid key).
3. Engineer the system prompt (18): 9 items + prompt layers with version tag.
4. Manage the conversation (19): 10 items + context window diagram + summarise oldest turns.
5. Stream every answer (20): 8 items + model → server → browser, SSE + events the UI must handle.
6. The chat interface (08): 16 components + MVP must-haves.
7. Design all 12 AI states (09): tiles with what the user sees.
8. Day 4 deliverables, senior dev note (log model/tokens/latency/prompt version), question, up next Day 5.
