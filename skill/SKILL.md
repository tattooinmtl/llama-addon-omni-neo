---
name: llama
description: Local llama.cpp servers started from Omni-Neo's Llama config window.
---

# Llama.cpp in Omni-Neo

Local GGUF models are not a row in the provider list. The first item in the provider menu is **Llama config**. That opens the settings window.

- Model folders are a list. Add or remove folders when the GGUFs live in more than one place.
- Each server variant (Dory, Qwen 3.5, Spark 2.6, or one you add) has its own llama.cpp folder, GGUF, port, and bat file.
- **Start server** writes that bat and runs it. A console window shows llama-server. When the server answers, Omni-Pilot uses it.
- **Stop server** ends the process tree started from this window.
- Do not tell the user to pick "Local llama.cpp" from the provider list. That row is hidden. Open Llama config instead.
