# God AI OS

A flexible AI chat system supporting multiple API providers and local models.

## Quick Start

1. Run the setup: `.\aios.ps1`
2. Launch the system: `.\launcher.ps1`
3. Configure API keys: `python manage_keys.py`
4. Start chatting!

## Available AI Services

### 🌐 API-Based (Cloud)
- **OpenAI** - GPT-4, GPT-4-turbo, GPT-3.5-turbo
- **OpenRouter** - Access GPT-4, Claude, Llama, Gemini, and more through one API

### 💻 Local (No API Key Required)
- **Ollama** - Run models like Llama, Mistral, CodeLlama locally
- **LM Studio** - User-friendly local model interface
- **Transformers** - Simple local models via Hugging Face

## Python Scripts

### API Management
- `manage_keys.py` - Add, view, and manage API keys for all services

### Chat Scripts
- `openai_chat.py` - Chat using OpenAI API (GPT-4, GPT-3.5-turbo)
- `openrouter_chat.py` - Chat using OpenRouter (multiple AI models)
- `ollama_chat.py` - Chat using local Ollama models
- `lmstudio_chat.py` - Chat using local LM Studio models
- `local_chat.py` - Basic local chat using transformers

### PowerShell Demonstrations
- `local_chat.ps1` - Simple PowerShell chat demo
- `api_chat.ps1` - PowerShell API integration demo
- `launcher.ps1` - Interactive launcher menu

## Setup Guide

### For OpenAI
1. Get API key from: https://platform.openai.com/api-keys
2. Run: `python manage_keys.py`
3. Add your OpenAI key
4. Run: `python openai_chat.py`

### For OpenRouter
1. Get FREE API key from: https://openrouter.ai/keys
2. Run: `python manage_keys.py`
3. Add your OpenRouter key
4. Run: `python openrouter_chat.py`
5. Choose from GPT-4, Claude, Llama, Gemini, and more!

### For Ollama (Local - FREE)
1. Download from: https://ollama.ai
2. Install and run Ollama
3. Pull a model: `ollama pull llama3.1`
4. Run: `python ollama_chat.py`

### For LM Studio (Local - FREE)
1. Download from: https://lmstudio.ai
2. Install and open LM Studio
3. Download a model from the Search tab
4. Load model in Local Server tab and start server
5. Run: `python lmstudio_chat.py`

## Requirements

- Windows PowerShell 7+ (recommended)
- Python 3.8+
- Internet connection for API-based services
- Required Python packages:
  - `openai` - for OpenAI API
  - `requests` - for API calls
  - `transformers` - for local models (optional)

## Installation

```bash
# Install required packages
pip install openai requests

# Optional: for local transformers
pip install transformers torch
```

## API Key Storage

API keys are securely stored in: `~/.god_ai_os/api_keys.json`

Use `manage_keys.py` to:
- Add/update API keys
- List configured services
- Delete API keys

## Features

- ✅ Multiple API provider support
- ✅ Local model support (no API key needed)
- ✅ Secure API key management with persistence
- ✅ Conversation history maintained during chat
- ✅ Model selection for each service
- ✅ Easy-to-use launcher interface
- ✅ Cross-platform Python scripts

## Notes

- OpenRouter provides access to many models with pay-per-use pricing
- Ollama and LM Studio are completely free for local use
- PowerShell scripts are primarily for demonstration
- Python scripts provide full AI functionality
