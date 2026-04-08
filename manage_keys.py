"""
API Key Management Tool
Manage API keys for various AI services
"""
from api_key_manager import APIKeyManager

def main():
    manager = APIKeyManager()
    
    print("\n" + "=" * 50)
    print("API Key Manager - God AI OS")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. List configured API keys")
        print("2. Add/Update API key")
        print("3. Delete API key")
        print("4. Exit")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == "1":
            manager.list_keys()
            
        elif choice == "2":
            print("\nCommon services:")
            print("  - OpenAI")
            print("  - OpenRouter")
            print("  - Anthropic")
            print("  - Google AI")
            print("  - Or enter custom service name")
            
            service = input("\nEnter service name: ").strip()
            if service:
                key = input(f"Enter API key for {service}: ").strip()
                if key:
                    manager.set_key(service, key)
                    print(f"✓ API key saved for {service}")
                else:
                    print("❌ No key entered")
            
        elif choice == "3":
            manager.list_keys()
            service = input("\nEnter service name to delete: ").strip()
            if service:
                manager.delete_key(service)
                
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
