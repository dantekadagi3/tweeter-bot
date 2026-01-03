"""
Twitter client module
Handles all interactions with Twitter API
"""

import json
from datetime import datetime
import tweepy
from src.auth import TwitterAuth
from src.config import Config
from src.logger import get_logger

logger = get_logger()


class TwitterClient:
    """Client for interacting with Twitter API"""
    
    def __init__(self):
        self.auth = TwitterAuth()
        self.client = self.auth.get_client_v2()
        self.api = self.auth.get_api_v1()
    
    def post_tweet(self, tweet_text):
        """
        Post a tweet using Twitter API v2
        
        Args:
            tweet_text: Text content of the tweet
        
        Returns:
            dict: Response data from Twitter API
        """
        try:
            logger.info(f"Attempting to post tweet: {tweet_text}")
            
            response = self.client.create_tweet(text=tweet_text)
            
            if response.data:
                tweet_id = response.data['id']
                logger.info(f"Tweet posted successfully! Tweet ID: {tweet_id}")
                
                self.save_last_tweet_info(tweet_text, tweet_id)
                
                return {
                    'success': True,
                    'tweet_id': tweet_id,
                    'tweet_text': tweet_text,
                    'timestamp': datetime.now().isoformat()
                }
            else:
                logger.error("Tweet posted but no response data received")
                return {
                    'success': False,
                    'error': 'No response data'
                }
                
        except tweepy.TweepyException as e:
            logger.error(f"Error posting tweet: {e}")
            return {
                'success': False,
                'error': str(e),
                'tweet_text': tweet_text
            }
        except Exception as e:
            logger.error(f"Unexpected error posting tweet: {e}")
            return {
                'success': False,
                'error': str(e),
                'tweet_text': tweet_text
            }
    
    def save_last_tweet_info(self, tweet_text, tweet_id):
        """
        Save information about the last posted tweet
        
        Args:
            tweet_text: Text of the tweet
            tweet_id: ID of the posted tweet
        """
        try:
            data = {
                'tweet_id': tweet_id,
                'tweet_text': tweet_text,
                'timestamp': datetime.now().isoformat(),
                'target_username': Config.TARGET_USERNAME
            }
            
            with open(Config.LAST_TWEET_FILE, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            logger.debug(f"Saved last tweet info to {Config.LAST_TWEET_FILE}")
            
        except Exception as e:
            logger.error(f"Error saving last tweet info: {e}")
    
    def get_last_tweet_info(self):
        """
        Get information about the last posted tweet
        
        Returns:
            dict: Last tweet information or None
        """
        try:
            if not Config.LAST_TWEET_FILE.exists():
                return None
            
            with open(Config.LAST_TWEET_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            return data
            
        except Exception as e:
            logger.error(f"Error reading last tweet info: {e}")
            return None
    
    def verify_connection(self):
        """
        Verify connection to Twitter API
        
        Returns:
            bool: True if connected, False otherwise
        """
        try:
            me = self.client.get_me()
            if me.data:
                logger.info(f"Connected as @{me.data.username}")
                return True
            return False
        except Exception as e:
            logger.error(f"Connection verification failed: {e}")
            return False