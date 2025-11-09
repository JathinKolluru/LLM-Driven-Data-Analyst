#!/usr/bin/env python3
"""
Helper script to create .env file from template.
"""

import os
from pathlib import Path

def create_env_file():
    """Create .env file from template if it doesn't exist."""
    env_path = Path(__file__).parent / ".env"
    env_example_path = Path(__file__).parent / ".env.example"
    
    if env_path.exists():
        print(f"✅ .env file already exists at {env_path}")
        return
    
    # Create .env.example if it doesn't exist
    if not env_example_path.exists():
        env_example_content = """# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Model selection
# OPENAI_MODEL=gpt-4o
# OPENAI_MODEL=gpt-4o-mini
"""
        env_example_path.write_text(env_example_content)
        print(f"✅ Created .env.example at {env_example_path}")
    
    # Create .env from template
    env_content = env_example_path.read_text()
    env_path.write_text(env_content)
    print(f"✅ Created .env file at {env_path}")
    print("\n⚠️  IMPORTANT: Please edit .env and add your OpenAI API key!")
    print("   Get your API key at: https://platform.openai.com/api-keys")

if __name__ == "__main__":
    create_env_file()

