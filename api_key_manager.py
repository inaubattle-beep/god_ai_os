import os
import json
from pathlib import Path

class APIKeyManager:
    def __init__(self):
        self.config_file = Path.home() / ".god_ai_os" / "api_keys.json"
        self.keys = self.load_keys()

    def load_keys(self):
        """Load API keys from config file"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}

    def save_keys(self):
        """Save API keys to config file"""
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.keys, f, indent=2)

    def get_key(self, service_name, required=True):
        """Get API key for a service, optionally prompt if not found"""
        if service_name in self.keys and self.keys[service_name]:
            return self.keys[service_name]
        
        if not required:
            return None
            
        print(f"\nAPI key not found for: {service_name}")
        key = input(f"Enter API key for {service_name} (or press Enter to skip): ").strip()
        
        if key:
            self.keys[service_name] = key
            self.save_keys()
            print(f"✓ API key saved for {service_name}")
        
        return key if key else None

    def set_key(self, service_name, key):
        """Set API key for a service"""
        self.keys[service_name] = key
        self.save_keys()

    def list_keys(self):
        """List all configured services"""
        if not self.keys:
            print("No API keys configured yet.")
            return
        
        print("\nConfigured API Services:")
        print("-" * 40)
        for service, key in self.keys.items():
            masked_key = key[:8] + "..." if len(key) > 8 else "***"
            print(f"  {service}: {masked_key}")
        print()

    def delete_key(self, service_name):
        """Delete API key for a service"""
        if service_name in self.keys:
            del self.keys[service_name]
            self.save_keys()
            print(f"✓ API key deleted for {service_name}")
        else:
            print(f"No API key found for {service_name}")
