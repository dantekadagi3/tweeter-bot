"""
Authentication module for Twitter API
Handles OAuth authentication and client initialization
"""

import tweepy
from src.config import Config
from src.logger import get_logger

logger = get_logger()


class TwitterAuth:
    """Handles Twitter API authentication"""
    
    def __init__(self):
        self.api_key = Config.API_KEY
        self.api_secret = Config.API_SECRET
        self.access_token = Config.ACCESS_TOKEN
        self.access_token_secret = Config.ACCESS_TOKEN_SECRET
        self.bearer_token = Config.BEARER_TOKEN
    
    def get_api_v1(self):
        """
        Get authenticated Twitter API v1.1 client
        Used for certain operations not available in v2
        """
        try:
            auth = tweepy.OAuth1UserHandler(
                self.api_key,
                self.api_secret,
                self.access_token,
                self.access_token_secret
            )
            api = tweepy.API(auth, wait_on_rate_limit=True)
            
            api.verify_credentials()
            logger.info("Twitter API v1.1 authentication successful")
            return api
            
        except tweepy.TweepyException as e:
            logger.error(f"Twitter API v1.1 authentication failed: {e}")
            raise
    
    def get_client_v2(self):
        """
        Get authenticated Twitter API v2 client
        Preferred for most modern operations
        """
        try:
            client = tweepy.Client(
                bearer_token=self.bearer_token,
                consumer_key=self.api_key,
                consumer_secret=self.api_secret,
                access_token=self.access_token,
                access_token_secret=self.access_token_secret,
                wait_on_rate_limit=True
            )
            
            me = client.get_me()
            if me.data:
                logger.info(f"Twitter API v2 authentication successful. Authenticated as: @{me.data.username}")
            return client
            
        except tweepy.TweepyException as e:
            logger.error(f"Twitter API v2 authentication failed: {e}")
            raise