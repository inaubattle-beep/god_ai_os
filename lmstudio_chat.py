"""
LM Studio Local API Chat
Run AI models locally with LM Studio
Download: https://lmstudio.ai
"""
import sys
import requests

def check_lmstudio_running():
    """Check if LM Studio server is running"""
    try:
        response = requests.get("http://localhost:1234/v1/models", timeout=2)
        return response.status_code == 200
    except:
        return False

def get_available_models():
    """Get list of loaded models in LM Studio"""
    try:
        response = requests.get("http://localhost:1234/v1/models")
        data = response.json()
        return [model["id"] for model in data.get("data", [])]
    except:
        return []

def main():
    print("LM Studio Local Chat")
    print("=" * 50)
    
    # Check if LM Studio is running
    if not check_lmstudio_running():
        print("\n❌ Error: LM Studio server is not running")
        print("\nTo use LM Studio:")
        print("1. Download LM Studio from: https://lmstudio.ai")
        print("2. Install and open LM Studio")
        print("3. Download a model from the 'Search' tab")
        print("4. Load the model in the 'Local Server' tab")
        print("5. Start the local server (default port: 1234)")
        print("6. Run this script again")
        sys.exit(1)
    
    # Get available models
    models = get_available_models()
    
    if not models:
        print("\n❌ No models loaded!")
        print("\nIn LM Studio:")
        print("1. Go to 'Local Server' tab")
        print("2. Load a model")
        print("3. Start the server")
        sys.exit(1)
    
    print(f"\n✓ LM Studio server is running")
    print(f"\nLoaded models:")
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
    
    print(f"\n✓ LM Studio Chat Ready! (Model: {model})")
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
                url="http://localhost:1234/v1/chat/completions",
                headers={
                    "Content-Type": "application/json"
                },
                json={
                    "model": model,
                    "messages": conversation_history,
                    "temperature": 0.7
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
            print(f"\nError communicating with LM Studio: {str(e)}\n")
        except Exception as e:
            print(f"\nError: {str(e)}\n")

if __name__ == "__main__":
    main()
