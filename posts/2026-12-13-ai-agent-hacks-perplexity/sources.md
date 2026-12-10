# Sources
- Perplexity, "How Perplexity defended against an autonomous AI attacker", 2 Dec 2026: https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker
  - Timeline 24 Oct to 8 Nov 2026; ~48,000 requests in 13 min on 2 Nov, peak >200 req/s, ~28,000 guessed routes; 40+ disposable accounts, ~290 proxy IPs; 277 tasks in 19.5 h, up to 14 in parallel; Cairn open-source agent harness.
  - Techniques: SSRF (incl. decimal/hex IP rewrites, DNS rebinding), object-storage path guessing, API route discovery, privilege escalation, cross-tenant ID swapping, repository and git-history mining (gitleaks); a live OAuth credential in deleted git history at "Company A".
  - Defences: outbound URL validation + authorization checks in place before the campaign; Computer agent linked accounts by IP, email domains, callback hosts; extra DNS/network/edge blocks shipped during the campaign; two other companies notified 4 Nov.
  - Caveat: agent-generated logs may overstate partial access; harvested credentials not verified.
- BleepingComputer, 2 Dec 2026 (other companies: AWS credentials, Kubernetes secrets, admin control of a customer workspace): https://www.bleepingcomputer.com/news/security/autonomous-ai-attack-targeted-perplexity-to-steal-cloud-credentials/
- CSO Online, 3 Dec 2026: https://www.csoonline.com/article/4256164/perplexity-caught-an-ai-attacker-casing-its-cloud.html
- OWASP API Security Top 10 2023: API1 Broken Object Level Authorization, API7 Server Side Request Forgery: https://owasp.org/API-Security/editions/2023/en/0x11-t10/
- gitleaks (secret scanner): https://github.com/gitleaks/gitleaks
