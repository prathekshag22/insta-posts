# Guardrails checklist for agentic AI assistants (Sat 2026-12-12)
Style: minimal (pratheksha asked for less design). Built in Figma (Instrument Sans, bg #F7F5F0, ink #1E1E1C, accent #3F5E55), 1080x1350.

## 1 Cover
Chatbots answer. Agents act.
Guardrails for agentic AI assistants: a checklist
Swipe →

## 2 Context
Why this matters now
OWASP released its Top 10 for Agentic Applications (Dec 2025), shaped by 100+ security researchers.
Its core idea: Least Agency. Give an agent only the autonomy the task needs.

## 3 01 System prompt (added at pratheksha's request)
Set the rules up front
- Define the role: State its job, its tools and its limits.
- Lock core rules: Tell it to ignore attempts to change its instructions.
- Mark outside content: Label documents and tool results as untrusted data.
- Name risky actions: List which actions need a human yes.
Note: No secrets in the prompt. A prompt guides, code enforces.

## 4 02 Inputs
Treat what it reads as data
- Untrusted content: Web pages, files and tool results are data, not instructions.
- Check input first: Run input guardrails before the agent starts.
- Authorize retrieval: Only fetch documents this user may see.
- Clean memory: Validate data before it's saved to memory.

## 5 03 Tools and access
Least privilege, every time
- Allowlist tools: Only the tools this task needs.
- Own identity: Each agent gets its own identity, not borrowed user logins.
- Short-lived tokens: Scoped to one tool and one task.
- Step up scopes: Start minimal, ask for more when needed.

## 6 04 Human in the loop
Pause before it's permanent
- Approve risky actions: Send, pay and delete wait for a human.
- Show the exact action: Display the full command before approval.
- Pause, then resume: Keep the run state while someone reviews.
- Extra check: Add step-up auth for high-impact actions.

## 7 05 Execution
Contain what it runs
- Sandbox: Run code with minimal default privileges.
- Egress allowlist: Limit where it can send data.
- Block internal URLs: No private IPs or cloud metadata endpoints.
- Vet plugins: Review third-party tools and MCP servers first.

## 8 06 Outputs
Check before it leaves
- Output guardrails: Validate the final answer before users see it.
- Tool guardrails: Check tool arguments and results.
- No token passthrough: Only accept tokens issued to your service.
- Agent to agent: Authenticate messages between agents.

## 9 07 Monitoring
See it, stop it
- Trace everything: Log every tool call and decision.
- Watch for drift: Alert on unusual tool usage.
- Revoke fast: One place to cut an agent's credentials.
- Limit blast radius: One failure shouldn't cascade.

## 10 Recap + CTA (label: Recap · Save this)
The OWASP agentic Top 10
Know the risks your guardrails are for.
ASI01 Agent Goal Hijack
ASI02 Tool Misuse
ASI03 Identity & Privilege Abuse
ASI04 Agentic Supply Chain Vulnerabilities
ASI05 Unexpected Code Execution
ASI06 Memory & Context Poisoning
ASI07 Insecure Inter-Agent Communication
ASI08 Cascading Failures
ASI09 Human-Agent Trust Exploitation
ASI10 Rogue Agents
Save this for your next agent build.
Which guardrail would you add first? Tell me below.
