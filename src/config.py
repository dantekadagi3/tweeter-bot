"""
Configuration module for Twitter bot
Loads and validates environment variables and settings
"""

import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


class Config:
    """Configuration class to hold all bot settings"""
    
    API_KEY = os.getenv("TWITTER_API_KEY")
    API_SECRET = os.getenv("TWITTER_API_SECRET")
    ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN")
    ACCESS_TOKEN_SECRET = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")
    BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")
    
    TARGET_USERNAME = os.getenv("TARGET_USERNAME", "@elonmusk")
    
    TWEET_SCHEDULE_DAY = os.getenv("TWEET_SCHEDULE_DAY", "monday")
    TWEET_SCHEDULE_TIME = os.getenv("TWEET_SCHEDULE_TIME", "10:00")
    
    TEMPLATES_PATH = BASE_DIR / "templates" / "tweets.json"
    LOGS_DIR = BASE_DIR / "logs"
    DATA_DIR = BASE_DIR / "data"
    LAST_TWEET_FILE = DATA_DIR / "last_tweet.json"
    
    MAX_TWEET_LENGTH = 280
    
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    @classmethod
    def validate(cls):
        """Validate that all required configuration is present"""
        required_fields = [
            ("TWITTER_API_KEY", cls.API_KEY),
            ("TWITTER_API_SECRET", cls.API_SECRET),
            ("TWITTER_ACCESS_TOKEN", cls.ACCESS_TOKEN),
            ("TWITTER_ACCESS_TOKEN_SECRET", cls.ACCESS_TOKEN_SECRET),
        ]
        
        missing = []
        for field_name, field_value in required_fields:
            if not field_value:
                missing.append(field_name)
        
        if missing:
            raise ValueError(
                f"Missing required environment variables: {', '.join(missing)}\n"
                "Please check your .env file"
            )
        
        cls.LOGS_DIR.mkdir(exist_ok=True)
        cls.DATA_DIR.mkdir(exist_ok=True)
        
        return True