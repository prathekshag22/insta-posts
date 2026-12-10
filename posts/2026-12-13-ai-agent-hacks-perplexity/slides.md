# News hot take: AI agent vs Perplexity (coral) - 8 slides, Figma frames 20:2, 20:21, 20:54, 20:91, 21:2, 21:22, 21:58, 21:70 at y=20200
Header on every slide: THIS WEEK IN AI · SECURITY

01 Pill REAL ATTACK · NOV 2026. "An AI agent spent 2 weeks trying to hack Perplexity". Stats: 48,000 requests in 13 minutes / 40+ throwaway accounts / ~290 proxy IPs to hide behind. "It got nothing. Here's what it tried, and what stopped it." Source line.
02 How it went: 24 Oct signs up with throwaway accounts / 2 Nov 48,000 requests in 13 minutes (200+/s, ~28,000 guessed routes) / 4 Nov Perplexity finds the attacker's server, warns two other companies / 8 Nov probing stops. Note THE ATTACKER: built on Cairn, 277 tasks in 19.5 h, up to 14 at once.
03 What it tried: SSRF / Storage guessing / Route sweep / Other users' data / Git history. Rotated 40+ accounts and ~290 proxy IPs.
04 What stopped it: Outbound URL checks / Authorization on every request / Logs read together / Fast fixes. Note: the top two were live before the attack began.
05 Two other companies weren't so lucky: AWS credentials, Kubernetes secrets, Password stores, Admin access to a customer workspace. THE SCARY ONE: live OAuth credential in deleted Git history. Caveat: from the agent's own logs, may be overstated; companies not named.
06 Check your own app: Block internal URLs / Check ownership / Scan all of Git history (gitleaks) / Rotate leaked keys / Watch sign-up patterns.
07 MY TAKE: AI didn't invent a new attack. It made the old ones cheap and tireless. SSRF and BOLA are both on the OWASP API Top 10 (2023). Rule: Two boring checks stopped an AI attacker. Ship the basics before the next feature.
08 Which would your app fail first? A) A URL field that can fetch internal addresses B) An old API key hiding in your Git history. Answer A or B / Send to backend dev / Save. Source.
