# Sources (checked 2026-12-05)
- Claude docs, How tool use works: client tool loop (request with tools → stop_reason "tool_use" → your app runs the tool → send tool_result with the original messages → repeat while stop_reason is "tool_use"); "The model can't run your code, so every tool call is a round trip": https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works
- OpenAI function calling guide: request with tools → receive tool call → execute on your side → send tool output back → final response or more tool calls: https://developers.openai.com/api/docs/guides/function-calling
- OpenAI Agents SDK, Guardrails and human review (input guardrails before the agent runs, output guardrails before the answer leaves): https://developers.openai.com/api/docs/guides/agents/guardrails-approvals
- OWASP LLM01:2025 Prompt Injection (system prompt constrains role/limits; segregate untrusted external content): https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- Chat history: both docs above resend the conversation (original messages + assistant response + tool results) on each request, so the app keeps history in its own store.
