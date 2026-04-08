"""
Ollama Local API Chat
Run AI models locally with Ollama
Download: https://ollama.ai
"""
import sys
import requests

def check_ollama_running():
    """Check if Ollama server is running"""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        return response.status_code == 200
    except:
        return False

def get_available_models():
    """Get list of installed Ollama models"""
    try:
        response = requests.get("http://localhost:11434/api/tags")
        data = response.json()
        return [model["name"] for model in data.get("models", [])]
    except:
        return []

def main():
    print("Ollama Local Chat")
    print("=" * 50)
    
    # Check if Ollama is running
    if not check_ollama_running():
        print("\n❌ Error: Ollama server is not running")
        print("\nTo use Ollama:")
        print("1. Download Ollama from: https://ollama.ai")
        print("2. Install and run Ollama")
        print("3. Pull a model: ollama pull llama3.1")
        print("4. Run this script again")
        sys.exit(1)
    
    # Get available models
    models = get_available_models()
    
    if not models:
        print("\n❌ No models found!")
        print("\nPull a model first:")
        print("  ollama pull llama3.1")
        print("  ollama pull mistral")
        print("  ollama pull codellama")
        sys.exit(1)
    
    print(f"\n✓ Ollama server is running")
    print(f"\nInstalled models:")
    for i, model in enumerate(models, 1):
        print(f"{i}. {model}")
    
    # Select model
    if len(models) == 1:
        model = models[0]
        print(f"\nUsing model: {model}")
    else:
        choice = input(f"\nSelect model (1-{len(models)}) [default: 1]: ").strip() or "1"
        try:
            model = models[int(choice) - 1]
        except:
            model = models[0]
    
    print(f"\n✓ Ollama Chat Ready! (Model: {model})")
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
                url="http://localhost:11434/api/chat",
                json={
                    "model": model,
                    "messages": conversation_history,
                    "stream": False
                }
            )
            
            response.raise_for_status()
            data = response.json()
            
            ai_response = data["message"]["content"]
            conversation_history.append({"role": "assistant", "content": ai_response})
            
            print(f"\nAI: {ai_response}\n")
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except requests.exceptions.RequestException as e:
            print(f"\nError communicating with Ollama: {str(e)}\n")
        except Exception as e:
            print(f"\nError: {str(e)}\n")

if __name__ == "__main__":
    main()
