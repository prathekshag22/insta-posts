# AI assistant system design (Sun 2026-12-13)
pratheksha's idea (2026-12-05): high-level system design of a complete AI assistant in a dashboard/web app, 1-2 slides.
Style: minimal Figma (file hBlcgMxp1cY3KyeEURLePP, frames p6_slide_1 / p6_slide_2).

## 1 Diagram (label: System design · AI assistant, 01/02)
What happens after you hit send
Main flow: Web app · chat (User sends a message) → Backend API (Auth, rate limits, context) → Input guardrails (Screen the message) → LLM + system prompt (Answers or asks for a tool) → Output guardrails (Check the final answer) → Answer to the user (Streamed back to the chat)
Side: Backend API ⇄ Chat history DB (Past turns, per user) "load / save"
Side: LLM → Tools (APIs, database, search) "tool call", Tools → LLM "clean result"

## 2 Steps (label: Step by step, 02/02)
The request, end to end
01 User sends a message from the chat in your app.
02 Backend checks auth and loads the chat history.
03 Input guardrails screen the message.
04 LLM gets system prompt, history, message and tools.
05 Needs data? It returns a tool call. Your code runs it.
06 Sanitize the result, then send it back to the LLM.
07 Output guardrails check the final answer.
08 Stream the answer, save the turn to the database.
Steps 05 and 06 repeat until no more tools are needed.
Save this for your next build.
What would you add to this design? Tell me below.
