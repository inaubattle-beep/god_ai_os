#!/usr/bin/env pwsh
# God AI OS Launcher

Write-Host "God AI OS Launcher" -ForegroundColor Green
Write-Host "==============================================" -ForegroundColor Yellow
Write-Host ""
Write-Host "API Management:" -ForegroundColor Cyan
Write-Host "  python manage_keys.py           - Manage API keys" -ForegroundColor White
Write-Host ""
Write-Host "API-Based Chat (Cloud):" -ForegroundColor Cyan
Write-Host "  python openai_chat.py           - OpenAI (GPT-4, GPT-3.5-turbo)" -ForegroundColor White
Write-Host "  python openrouter_chat.py       - OpenRouter (GPT-4, Claude, Llama, etc.)" -ForegroundColor White
Write-Host ""
Write-Host "Local Chat (No API Key Required):" -ForegroundColor Cyan
Write-Host "  python ollama_chat.py           - Ollama (requires Ollama installed)" -ForegroundColor White
Write-Host "  python lmstudio_chat.py         - LM Studio (requires LM Studio running)" -ForegroundColor White
Write-Host "  python local_chat.py            - Transformers (basic local model)" -ForegroundColor White
Write-Host ""
Write-Host "PowerShell Demos:" -ForegroundColor Cyan
Write-Host "  .\local_chat.ps1                - Local chat demo" -ForegroundColor DarkGray
Write-Host "  .\api_chat.ps1                  - API chat demo" -ForegroundColor DarkGray
Write-Host ""
Write-Host "Setup:" -ForegroundColor Cyan
Write-Host "  .\aios.ps1                      - Re-run setup" -ForegroundColor White
Write-Host ""
Write-Host "Tip: Start with 'python manage_keys.py' to configure API keys" -ForegroundColor Yellow
Write-Host "Tip: Ollama and LM Studio are great for free local AI!" -ForegroundColor Yellow
