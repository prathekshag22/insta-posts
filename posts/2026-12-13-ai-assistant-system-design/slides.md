# AI assistant system design (Sun 2026-12-13)
pratheksha's idea (2026-12-05): high-level system design of a complete AI assistant in a dashboard/web app, 1-2 slides.
Style v2: colourful architecture diagram (her pick 2026-12-05: 'architectural templates, colourful, no neon'). Figma frames p6v2_slide_1 / p6v2_slide_2. Colour = component type: client blue #3A6EA5, backend green #2F7A55, guardrail coral #C0583F, AI violet #6B52B0, data/tools amber #A8741A, on #FBF9F4.

## 1 Diagram (label: System design · AI assistant, 01/02)
What happens after / you hit send
Boxes (category / title / sub): Client Chat UI (In your dashboard); Guardrail Input check (Screens the message); Backend Orchestrator (Auth, rate limits); Data & tools Chat history DB (Turns per user); Guardrail Sanitizer (Cleans tool results); AI model LLM (+ system prompt); Guardrail Output check (Checks the answer); Data & tools Tools & APIs (Search, DB, services)
Numbered arrows 01-08 match slide 2. Legend: Client, Backend, Guardrail, AI model, Data & tools. "Numbers match the steps on the next slide."

## 2 Steps (label: Step by step, 02/02)
The request, end to end
01 User sends a message from the chat UI.
02 Orchestrator checks auth, loads chat history.
03 Input check screens the message.
04 LLM gets system prompt, history, message, tools.
05 Needs data? It asks for a tool. Your code runs it.
06 Sanitize the result, send it back to the LLM.
07 Output check reviews the final answer.
08 Stream the answer, save the turn to the DB.
Steps 05 and 06 repeat until no more tools are needed.
Save this for your next build.
What would you add to this design? Tell me below.
