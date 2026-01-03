"""
Scheduler module
Handles scheduling of weekly tweets
"""

import time
import schedule
from datetime import datetime
from src.config import Config
from src.logger import get_logger
from src.twitter_client import TwitterClient
from src.tweet_generator import TweetGenerator

logger = get_logger()


class TweetScheduler:
    """Handles scheduling and execution of tweets"""
    
    def __init__(self):
        self.twitter_client = TwitterClient()
        self.tweet_generator = TweetGenerator()
        self.target_username = Config.TARGET_USERNAME
        self.schedule_day = Config.TWEET_SCHEDULE_DAY.lower()
        self.schedule_time = Config.TWEET_SCHEDULE_TIME
    
    def send_weekly_tweet(self):
        """Execute the weekly tweet task"""
        logger.info("="*60)
        logger.info("Starting scheduled weekly tweet task")
        logger.info(f"Target: {self.target_username}")
        logger.info(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info("="*60)
        
        try:
            tweet_text = self.tweet_generator.generate_tweet(self.target_username)
            
            if not self.tweet_generator.validate_tweet(tweet_text):
                logger.error("Generated tweet failed validation")
                return False
            
            result = self.twitter_client.post_tweet(tweet_text)
            
            if result['success']:
                logger.info("Weekly tweet task completed successfully")
                logger.info("="*60)
                return True
            else:
                logger.error(f"Weekly tweet task failed: {result.get('error', 'Unknown error')}")
                logger.info("="*60)
                return False
                
        except Exception as e:
            logger.error(f"Error in weekly tweet task: {e}")
            logger.info("="*60)
            return False
    
    def setup_schedule(self):
        """Set up the weekly schedule"""
        day_mapping = {
            'monday': schedule.every().monday,
            'tuesday': schedule.every().tuesday,
            'wednesday': schedule.every().wednesday,
            'thursday': schedule.every().thursday,
            'friday': schedule.every().friday,
            'saturday': schedule.every().saturday,
            'sunday': schedule.every().sunday
        }
        
        if self.schedule_day not in day_mapping:
            logger.error(f"Invalid schedule day: {self.schedule_day}")
            logger.info("Using Monday as default")
            self.schedule_day = 'monday'
        
        day_schedule = day_mapping[self.schedule_day]
        day_schedule.at(self.schedule_time).do(self.send_weekly_tweet)
        
        logger.info(f"Scheduled weekly tweets for every {self.schedule_day.capitalize()} at {self.schedule_time}")
    
    def run_once(self):
        """Run the tweet task immediately (manual trigger)"""
        logger.info("Manual tweet trigger requested")
        return self.send_weekly_tweet()
    
    def run_scheduler(self):
        """Run the scheduler loop"""
        self.setup_schedule()
        
        logger.info("Scheduler started. Bot is now running...")
        logger.info("Press Ctrl+C to stop")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)
                
        except KeyboardInterrupt:
            logger.info("Scheduler stopped by user")
        except Exception as e:
            logger.error(f"Scheduler error: {e}")
            raise