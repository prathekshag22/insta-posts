# Sources (checked 2026-12-05)
- NN/g, AI chatbot design guidelines: https://nngroup.com/articles/ai-chatbots-design-guidelines
- NN/g, prompt suggestions: https://www.nngroup.com/articles/prompt-suggestions/
- NN/g, designing use-case prompt suggestions: https://www.nngroup.com/articles/designing-use-case-prompt-suggestions/
- Smashing, making LLM chat experiences more accessible (live regions, focus): https://smashingmagazine.com/2026/11/making-immersive-llm-chat-experiences-more-accessible/
- WCAG quick reference (1.4.3 contrast minimum 4.5:1): https://www.w3.org/WAI/wcag21/quickref/
- Instagram API image aspect ratio 4:5 to 1.91:1, 10 carousel items max: https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media

## Line-by-line verification (2026-12-05)
- First screen (real starter tasks, say what it can/can't do): NN/g chatbot guidelines: opening message states what the bot helps with, avoid vague overpromising greetings, clickable suggested prompts.
- Progress within a second: NN/g response-time limits ("1 second keeps the user's flow of thought seamless"): https://www.nngroup.com/alertbox/response-times.html
- Line length 45–75 chars: Bringhurst, The Elements of Typographic Style ("45 to 75 characters"); Baymard recommends 50–75: https://baymard.com/blog/line-length-readability. WCAG 1.4.8 says max 80.
- Share/export, history: NN/g ("let users save, download, or share useful chat content").
- Screen readers: chat log uses a live region (role="log" implies aria-live="polite"). Smashing (Nov 2026) adds: announce the reply once streaming finishes and keep focus in the input.
- Contrast 4.5:1 = WCAG 2.x SC 1.4.3 (AA).
- Composer conventions (Enter/Shift+Enter, stop button, edit/regenerate, code copy): common UI conventions, no single source claimed.
