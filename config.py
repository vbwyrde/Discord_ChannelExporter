"""
Configuration management for Discord Exporter
Loads settings from environment variables and provides defaults
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for Discord Exporter"""
    
    # Bot Token (required)
    BOT_TOKEN = os.getenv('DISCORD_BOT_TOKEN')
    
    # Default settings
    DEFAULT_OUTPUT_DIR = Path(os.getenv('DEFAULT_OUTPUT_DIR', 'exports'))
    DEFAULT_FORMAT = os.getenv('DEFAULT_FORMAT', 'markdown')
    
    # File size limits (in bytes)
    # Discord limits: 25MB for free users, 500MB for Nitro
    # We'll use conservative 20MB to be safe
    MAX_FILE_SIZE = 20 * 1024 * 1024  # 20MB
    
    # Export settings
    MESSAGES_PER_PROGRESS_UPDATE = 100
    
    @classmethod
    def validate(cls):
        """Validate that required configuration is present"""
        if not cls.BOT_TOKEN:
            raise ValueError(
                "DISCORD_BOT_TOKEN not found in environment variables.\n"
                "Please create a .env file with your bot token.\n"
                "See .env.example for template."
            )
        return True
    
    @classmethod
    def ensure_output_dir(cls):
        """Ensure the output directory exists"""
        cls.DEFAULT_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        return cls.DEFAULT_OUTPUT_DIR

