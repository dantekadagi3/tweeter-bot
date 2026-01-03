"""
Tweet generation module
Handles loading templates and generating tweets
"""

import json
import random
from pathlib import Path
from src.config import Config
from src.logger import get_logger

logger = get_logger()


class TweetGenerator:
    """Generates tweets from templates"""
    
    def __init__(self, templates_path=None):
        self.templates_path = templates_path or Config.TEMPLATES_PATH
        self.templates = []
        self.load_templates()
    
    def load_templates(self):
        """Load tweet templates from JSON file"""
        try:
            if not self.templates_path.exists():
                logger.warning(f"Templates file not found at {self.templates_path}")
                self.create_default_templates()
            
            with open(self.templates_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.templates = data.get('templates', [])
            
            if not self.templates:
                logger.warning("No templates found, using defaults")
                self.templates = self.get_default_templates()
            
            logger.info(f"Loaded {len(self.templates)} tweet templates")
            
        except json.JSONDecodeError as e:
            logger.error(f"Error parsing templates JSON: {e}")
            self.templates = self.get_default_templates()
        except Exception as e:
            logger.error(f"Error loading templates: {e}")
            self.templates = self.get_default_templates()
    
    def get_default_templates(self):
        """Return default tweet templates"""
        return [
            "Hey {username}! Just wanted to say hello and share some thoughts with you today. #Networking",
            "{username} Hope you're having a great week! Looking forward to your next update. #Community",
            "Checking in {username}! Always appreciate your insights and perspective. #ThoughtLeadership",
            "{username} Sending positive vibes your way this week! Keep up the amazing work. #Motivation",
            "Hello {username}! Your work continues to inspire. Have a wonderful week ahead! #Inspiration"
        ]
    
    def create_default_templates(self):
        """Create default templates file"""
        try:
            self.templates_path.parent.mkdir(parents=True, exist_ok=True)
            
            default_data = {
                "templates": self.get_default_templates(),
                "hashtags": [
                    "#Networking",
                    "#Community",
                    "#ThoughtLeadership",
                    "#Motivation",
                    "#Inspiration"
                ]
            }
            
            with open(self.templates_path, 'w', encoding='utf-8') as f:
                json.dump(default_data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Created default templates file at {self.templates_path}")
            
        except Exception as e:
            logger.error(f"Error creating default templates: {e}")
    
    def generate_tweet(self, username):
        """
        Generate a tweet using a random template
        
        Args:
            username: Target Twitter username (with or without @)
        
        Returns:
            str: Generated tweet text
        """
        if not username.startswith('@'):
            username = f'@{username}'
        
        if not self.templates:
            logger.error("No templates available")
            raise ValueError("No tweet templates available")
        
        template = random.choice(self.templates)
        tweet = template.format(username=username)
        
        if len(tweet) > Config.MAX_TWEET_LENGTH:
            logger.warning(f"Generated tweet exceeds {Config.MAX_TWEET_LENGTH} characters, truncating")
            tweet = tweet[:Config.MAX_TWEET_LENGTH - 3] + "..."
        
        logger.info(f"Generated tweet: {tweet}")
        return tweet
    
    def validate_tweet(self, tweet_text):
        """
        Validate tweet text
        
        Args:
            tweet_text: Tweet text to validate
        
        Returns:
            bool: True if valid, False otherwise
        """
        if not tweet_text or not tweet_text.strip():
            logger.error("Tweet text is empty")
            return False
        
        if len(tweet_text) > Config.MAX_TWEET_LENGTH:
            logger.error(f"Tweet exceeds {Config.MAX_TWEET_LENGTH} character limit")
            return False
        
        return True