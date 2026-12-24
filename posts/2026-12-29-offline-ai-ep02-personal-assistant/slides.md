# Offline AI · EP 02: Turn your laptop into a personal AI assistant (green) - 8 slides
01 COVER chip STEP-BY-STEP. Turn your laptop into a personal AI assistant. Pills: Your rules / one small text file · Your files / PDFs, notes, code · Your apps / a local API. Swipe for the 5-step build.
02 The 4 layers. MODEL llama3.2 via Ollama (EP 01) / RULES a Modelfile with your instructions / CHAT the Ollama app or Open WebUI / CONNECT the local API on your laptop. Note: Ollama: "We don't see your prompts or data when you run locally."
03 STEP 1 Write its rules. Modelfile code block (FROM llama3.2 / PARAMETER temperature 0.3 / SYSTEM """You are my study assistant. Answer in short bullet points. Say when you're not sure."""). Lower temperature = steadier, less random answers.
04 STEP 2 Build it, then run it. $ ollama create my-assistant -f Modelfile / $ ollama run my-assistant / >>> Explain RAG in 3 bullets. ollama list shows it next to your other models.
05 STEP 3 Give it a chat window. Ollama app (Mac, Windows): pick my-assistant from the model menu · Open WebUI (in your browser): pip install open-webui, open-webui serve, localhost:8080 (Python 3.11 or 3.12). Note: fully offline? set OFFLINE_MODE.
06 STEP 4 Let it read your files. Ollama app: drag in a PDF, text or code file · Open WebUI: drop a file in chat or build a knowledge base. Tip: long docs need a longer context length, which uses more memory.
07 STEP 5 Call it from your code. curl localhost:11434/api/chat with model my-assistant, stream false. It only listens on your own machine (127.0.0.1) unless you change OLLAMA_HOST.
08 What would you add first? A) Chat with my PDFs B) Hook it into my scripts. Save / Send to a friend / Up next: Offline AI EP 03.
