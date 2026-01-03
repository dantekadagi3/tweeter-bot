"""
Main entry point for Twitter Bot
Handles command-line arguments and bot initialization
"""

import sys
import argparse
from src.config import Config
from src.logger import get_logger
from src.scheduler import TweetScheduler
from src.twitter_client import TwitterClient

logger = get_logger()


def test_connection():
    """Test Twitter API connection"""
    logger.info("Testing Twitter API connection...")
    try:
        Config.validate()
        client = TwitterClient()
        if client.verify_connection():
            logger.info("✓ Connection test successful!")
            return True
        else:
            logger.error("✗ Connection test failed")
            return False
    except Exception as e:
        logger.error(f"✗ Connection test failed: {e}")
        return False


def send_tweet_now():
    """Send a tweet immediately"""
    logger.info("Sending tweet immediately...")
    try:
        Config.validate()
        scheduler = TweetScheduler()
        success = scheduler.run_once()
        
        if success:
            logger.info("✓ Tweet sent successfully!")
            return True
        else:
            logger.error("✗ Failed to send tweet")
            return False
            
    except Exception as e:
        logger.error(f"✗ Error sending tweet: {e}")
        return False


def start_scheduler():
    """Start the scheduler for automatic weekly tweets"""
    logger.info("Starting Twitter Bot scheduler...")
    try:
        Config.validate()
        scheduler = TweetScheduler()
        scheduler.run_scheduler()
        
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Fatal error in scheduler: {e}")
        sys.exit(1)


def show_last_tweet():
    """Display information about the last tweet"""
    try:
        Config.validate()
        client = TwitterClient()
        last_tweet = client.get_last_tweet_info()
        
        if last_tweet:
            logger.info("Last Tweet Information:")
            logger.info(f"  Tweet ID: {last_tweet.get('tweet_id')}")
            logger.info(f"  Text: {last_tweet.get('tweet_text')}")
            logger.info(f"  Target: {last_tweet.get('target_username')}")
            logger.info(f"  Timestamp: {last_tweet.get('timestamp')}")
        else:
            logger.info("No previous tweet information found")
            
    except Exception as e:
        logger.error(f"Error retrieving last tweet info: {e}")


def main():
    """Main entry point with command-line argument parsing"""
    parser = argparse.ArgumentParser(
        description='Twitter Bot - Automated weekly tweets',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m src.main --schedule    Start the scheduler (runs continuously)
  python -m src.main --now         Send a tweet immediately
  python -m src.main --test        Test Twitter API connection
  python -m src.main --last        Show last tweet information
        """
    )
    
    parser.add_argument(
        '--schedule',
        action='store_true',
        help='Start the scheduler for automatic weekly tweets'
    )
    
    parser.add_argument(
        '--now',
        action='store_true',
        help='Send a tweet immediately (manual trigger)'
    )
    
    parser.add_argument(
        '--test',
        action='store_true',
        help='Test Twitter API connection'
    )
    
    parser.add_argument(
        '--last',
        action='store_true',
        help='Show information about the last tweet'
    )
    
    args = parser.parse_args()
    
    if args.test:
        success = test_connection()
        sys.exit(0 if success else 1)
    
    elif args.now:
        success = send_tweet_now()
        sys.exit(0 if success else 1)
    
    elif args.last:
        show_last_tweet()
        sys.exit(0)
    
    elif args.schedule:
        start_scheduler()
    
    else:
        parser.print_help()
        sys.exit(0)


if __name__ == "__main__":
    main()