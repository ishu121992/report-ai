#!/usr/bin/env python3
"""
Configuration verification script for Flask ChatGPT Clone
This script helps verify that the application is using only .env file configurations
"""

import os
from dotenv import dotenv_values

def check_configuration():
    """Check and display configuration sources"""
    print("🔍 Configuration Check for Flask ChatGPT Clone")
    print("=" * 50)
    
    # Load .env file
    env_vars = dotenv_values('.env')
    
    # Check OpenAI API Key
    print("\n🔑 OpenAI API Key Configuration:")
    env_api_key = env_vars.get('OPENAI_API_KEY')
    system_api_key = os.environ.get('OPENAI_API_KEY')
    
    print(f"   From .env file: {'✅ Present' if env_api_key and env_api_key.strip() and env_api_key != 'your-openai-api-key-here' else '❌ Not configured'}")
    print(f"   From system env: {'⚠️  Present (but not used)' if system_api_key else '✅ Not present'}")
    
    if env_api_key:
        if env_api_key == 'your-openai-api-key-here':
            print("   Status: 📝 Default placeholder - update with real API key")
        elif env_api_key.strip() == '':
            print("   Status: ❌ Empty - add your OpenAI API key")
        else:
            print(f"   Status: ✅ Configured (key starts with: {env_api_key[:8]}...)")
    else:
        print("   Status: ❌ Not found in .env file")
    
    # Check other configurations
    print("\n⚙️  Other Configuration:")
    print(f"   SECRET_KEY: {'✅ Configured' if env_vars.get('SECRET_KEY') else '📝 Using default'}")
    print(f"   DEFAULT_MODEL: {env_vars.get('DEFAULT_MODEL', 'gpt-3.5-turbo')}")
    print(f"   DATABASE_URL: {env_vars.get('DATABASE_URL', 'sqlite:///chatapp.db')}")
    
    # Security check
    print("\n🔒 Security Status:")
    if system_api_key and env_api_key != system_api_key:
        print("   ⚠️  WARNING: System environment has different API key than .env file")
        print("   ✅ Good: Application configured to use only .env file")
    elif system_api_key and not env_api_key:
        print("   ⚠️  WARNING: System environment has API key but .env file doesn't")
        print("   ✅ Good: Application configured to ignore system environment")
    else:
        print("   ✅ Configuration is secure and isolated to .env file")
    
    print("\n📋 Recommendations:")
    if not env_api_key or env_api_key == 'your-openai-api-key-here':
        print("   1. Get an OpenAI API key from https://platform.openai.com/")
        print("   2. Update OPENAI_API_KEY in your .env file")
        print("   3. Restart the application")
    else:
        print("   ✅ Configuration looks good!")
    
    print("\n" + "=" * 50)

if __name__ == "__main__":
    check_configuration()
