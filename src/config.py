"""
Configuration management for the LLM-Driven Data Analyst Agent.

Loads environment variables and provides configuration settings.
"""

import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Application configuration loaded from environment variables."""
    
    # OpenAI API Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o")
    
    # Execution settings
    MAX_CODE_LENGTH: int = 5000  # Maximum length of generated code
    ALLOWED_MODULES: list[str] = [
        "pandas",
        "numpy",
        "plotly",
        "plotly.express",
        "plotly.graph_objects",
    ]
    
    @classmethod
    def validate(cls) -> None:
        """Validate that required configuration is present."""
        if not cls.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY is not set. Please create a .env file with your API key."
            )
    
    @classmethod
    def get_openai_config(cls) -> dict[str, str]:
        """Get OpenAI configuration as a dictionary."""
        return {
            "api_key": cls.OPENAI_API_KEY,
            "model": cls.OPENAI_MODEL,
        }

