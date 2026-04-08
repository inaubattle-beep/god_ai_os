"""
OpenRouter API Chat
Access multiple AI models through OpenRouter (GPT-4, Claude, Llama, etc.)
Website: https://openrouter.ai
"""
import os
import sys
import requests

from api_key_manager import APIKeyManager

def main():
    manager = APIKeyManager()
    api_key = manager.get_key("OpenRouter", required=True)
    
    if not api_key:
        print("Error: OpenRouter API key is required")
        print("Get your free API key at: https://openrouter.ai/keys")
        sys.exit(1)
    
    # Popular models on OpenRouter
    print("\nPopular models on OpenRouter:")
    print("1. openai/gpt-4o (GPT-4 Optimized)")
    print("2. anthropic/claude-3.5-sonnet (Claude 3.5)")
    print("3. meta-llama/llama-3.1-70b-instruct (Llama 3.1)")
    print("4. google/gemini-pro-1.5 (Gemini Pro)")
    print("5. mistralai/mistral-large (Mistral Large)")
    print("6. custom (enter your own model ID)")
    
    model_choice = input("\nSelect model (1-6) [default: 1]: ").strip() or "1"
    
    models = {
        "1": "openai/gpt-4o",
        "2": "anthropic/claude-3.5-sonnet",
        "3": "meta-llama/llama-3.1-70b-instruct",
        "4": "google/gemini-pro-1.5",
        "5": "mistralai/mistral-large"
    }
    
    if model_choice == "6":
        model = input("Enter model ID (e.g., openai/gpt-4): ").strip()
    else:
        model = models.get(model_choice, "openai/gpt-4o")
    
    print(f"\n✓ OpenRouter Chat Ready! (Model: {model})")
    print("Type 'exit' or 'quit' to end the conversation\n")
    
    conversation_history = []
    
    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue
                
            if user_input.lower() in ["exit", "quit"]:
                print("\nGoodbye!")
                break
            
            conversation_history.append({"role": "user", "content": user_input})
            
            response = requests.post(
                url="https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "https://github.com/god-ai-os",  # Optional
                },
                json={
                    "model": model,
                    "messages": conversation_history
                }
            )
            
            response.raise_for_status()
            data = response.json()
            
            ai_response = data["choices"][0]["message"]["content"]
            conversation_history.append({"role": "assistant", "content": ai_response})
            
            print(f"\nAI: {ai_response}\n")
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except requests.exceptions.RequestException as e:
            print(f"\nError: {str(e)}")
            if hasattr(e.response, 'text'):
                print(f"Details: {e.response.text}")
            print("Make sure your API key is valid and you have internet connection\n")
        except Exception as e:
            print(f"\nError: {str(e)}\n")

if __name__ == "__main__":
    main()
