Status: SCHEDULED Sun 2026-12-13 10:00 IST (Metricool uuid 6341593014494315792, id 462708256). Approved by pratheksha ("ok", 10:15 PM 12-10).
Design: Figma hBlcgMxp1cY3KyeEURLePP, frames px_s01..px_s08 (y=20200).

An AI agent spent 2 weeks trying to hack Perplexity. It sent 48,000 requests in 13 minutes and got nothing 👇

What it tried:
1. Tricking the server into fetching internal URLs (SSRF)
2. Guessing paths to secret files
3. Opening other users' chats and files
4. Digging through Git history, even deleted commits, for keys

What stopped it: two boring checks that were already in place. Outbound URL validation and authorization on every request.

Two other companies it hit weren't so lucky. One had a live credential sitting in Git history they'd already deleted.

My take: AI didn't invent a new attack. It made the old ones cheap and tireless. Ship the basics before the next feature.

Source: Perplexity's security blog, 2 Dec 2026.

💬 Which would your app fail first? A) a URL field that fetches internal addresses or B) an old key in Git history. Answer A or B
📩 Send this to the backend dev on your team
🔖 Save it for your next security review

#aisecurity #cybersecurity #appsec #websecurity #ssrf #owasp #aiagents #devsecops #backenddevelopment #softwareengineering #cloudsecurity #ainews #developers #perplexity
