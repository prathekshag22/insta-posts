Status: DRAFT, awaiting pratheksha's approval. Proposed Tue 2026-12-29 10:00 IST (Metricool best Tuesday hour).
Design: Figma hBlcgMxp1cY3KyeEURLePP, frames oa2_s01..oa2_s08 (y=25000). Slides 3-8 were revised 12-24 after the Figma MCP call limit was hit, re-rendered in the same style with HTML (/tmp render, Instrument Sans/JetBrains Mono/Caveat). The PNGs here are the source of truth; Figma frames 3, 5, 7 are out of date. 8 slides.

Your laptop can be a personal AI assistant, not just a chatbot. 🧠

Last time we ran Llama 3.2 locally with Ollama. This time we give it rules, a chat window, your files and an API, all on your own machine.

The build in 5 steps:
1. Write a Modelfile with its rules (FROM llama3.2 + a SYSTEM prompt)
2. ollama create my-assistant -f Modelfile, then ollama run my-assistant
3. Chat in the Ollama app, or in Open WebUI at localhost:8080
4. Drag in a PDF, text or code file and ask about it
5. Call it from Python with pip install ollama

The best part: by default Ollama only listens on your own laptop, so your notes stay with you. 🔒

🔖 Save this for your build
💬 What would you add first? A) chat with my PDFs or B) hook it into my scripts
📩 Send it to a friend who studies
➡️ Up next: chat with your PDFs, fully offline

#LocalLLM #Ollama #LocalAI #OpenWebUI #PersonalAI #AIAssistant #OpenSourceAI #GenerativeAI #LLM #AIEngineering #Python #DeveloperCommunity #TechTips #Developers

## Alt text (one per slide)
1. Cover: "Turn your laptop into a personal AI assistant" with your rules, your files and your apps.
2. What you're building: four layers, model (Llama 3.2 through Ollama), rules (a Modelfile), chat (Ollama app or Open WebUI) and connect (the local API).
3. Step 1: save a Modelfile (no extension) with FROM llama3.2, PARAMETER temperature 0.3 and a SYSTEM prompt for a study assistant.
4. Step 2: ollama create my-assistant -f Modelfile, ollama run my-assistant, plus ollama list and ollama rm.
5. Step 3: chat in the Ollama app (Mac and Windows), or on any OS install Open WebUI with python -m pip install open-webui and open-webui serve.
6. Step 4: drag a PDF, text or code file into the Ollama app or Open WebUI and ask about it; small models can miss details, so double-check.
7. Step 5: a Python script using the ollama library's chat function with model my-assistant.
8. Question: What would you add first? A chat with my PDFs, B hook it into my scripts. Save, send, up next: chat with your PDFs, fully offline.
