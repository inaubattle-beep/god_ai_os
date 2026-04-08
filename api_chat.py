"""
DEPRECATED: This file is deprecated. Please use the new scripts:
- openai_chat.py      (for OpenAI API)
- openrouter_chat.py  (for OpenRouter - access multiple AI models)
- ollama_chat.py      (for local Ollama models)
- lmstudio_chat.py    (for local LM Studio models)
"""
import sys

print("\n" + "=" * 60)
print("NOTICE: This script is deprecated!")
print("=" * 60)
print("\nPlease use the new API chat scripts:")
print("  python openai_chat.py      - OpenAI (GPT-4, GPT-3.5)")
print("  python openrouter_chat.py  - OpenRouter (Claude, Llama, etc.)")
print("  python ollama_chat.py      - Ollama (local models)")
print("  python lmstudio_chat.py    - LM Studio (local models)")
print("\nOr manage your API keys:")
print("  python manage_keys.py")
print("=" * 60 + "\n")

sys.exit(0)
