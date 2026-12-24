# Sources: Offline AI EP 02, turn your laptop into a personal AI assistant (checked 2026-12-24)

- Ollama Modelfile reference (FROM, PARAMETER temperature / num_ctx, SYSTEM; `ollama create <name> -f ./Modelfile`, `ollama run <name>`): https://docs.ollama.com/modelfile
- Ollama desktop app for macOS and Windows: chat, drag and drop text, PDF and code files, longer context needs more memory (30 Jul 2025): https://ollama.com/blog/new-app
- Ollama chat API, `curl http://localhost:11434/api/chat`, `"stream": false`: https://docs.ollama.com/api/chat
- Ollama FAQ: "We don't see your prompts or data when you run locally"; binds to 127.0.0.1:11434 by default (OLLAMA_HOST to change): https://docs.ollama.com/faq
- Open WebUI quick start: `python -m pip install open-webui`, `open-webui serve`, http://localhost:8080, Python 3.11/3.12, chat with documents / knowledge base, OFFLINE_MODE: https://docs.openwebui.com/getting-started/quick-start/
- Llama 3.2 on Ollama (base model from EP 01): https://ollama.com/library/llama3.2
- Ollama Python library, pip install ollama, chat(): https://github.com/ollama/ollama-python
