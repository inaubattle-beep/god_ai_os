"""
OpenAI API Chat
Supports GPT-4, GPT-3.5-turbo, and other OpenAI models
"""
import os
import sys

try:
    from openai import OpenAI
except ImportError:
    print("Error: openai package not installed")
    print("Install with: pip install openai")
    sys.exit(1)

from api_key_manager import APIKeyManager

def main():
    manager = APIKeyManager()
    api_key = manager.get_key("OpenAI", required=True)
    
    if not api_key:
        print("Error: OpenAI API key is required")
        sys.exit(1)
    
    client = OpenAI(api_key=api_key)
    
    # Let user choose model
    print("\nAvailable OpenAI models:")
    print("1. gpt-4o (GPT-4 Optimized)")
    print("2. gpt-4-turbo")
    print("3. gpt-4")
    print("4. gpt-3.5-turbo")
    
    model_choice = input("\nSelect model (1-4) [default: 1]: ").strip() or "1"
    
    models = {
        "1": "gpt-4o",
        "2": "gpt-4-turbo",
        "3": "gpt-4",
        "4": "gpt-3.5-turbo"
    }
    
    model = models.get(model_choice, "gpt-4o")
    
    print(f"\n✓ OpenAI Chat Ready! (Model: {model})")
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
            
            response = client.chat.completions.create(
                model=model,
                messages=conversation_history
            )
            
            ai_response = response.choices[0].message.content
            conversation_history.append({"role": "assistant", "content": ai_response})
            
            print(f"\nAI: {ai_response}\n")
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Make sure your API key is valid and you have internet connection\n")

if __name__ == "__main__":
    main()
