# Twitter Bot - Automated Weekly Tweets

A production-ready Python automation system that automatically sends tweets directed to a specific person once every week.

## Features

- 🤖 **Automated Weekly Tweets**: Set it and forget it - tweets are sent automatically
- 🎲 **Random Templates**: Rotates between multiple tweet templates to avoid repetition
- 🔒 **Secure**: API credentials stored in environment variables
- 📝 **Comprehensive Logging**: Full audit trail of all bot activities
- 🛡️ **Error Handling**: Robust error handling and rate limit compliance
- ⚙️ **Flexible Configuration**: Easy to customize via environment variables
- 🧪 **Testing Mode**: Test connection and send tweets manually before scheduling

## Project Structure
```
twitter-bot/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── main.py               # Entry point with CLI
│   ├── config.py             # Configuration management
│   ├── auth.py               # Twitter authentication
│   ├── tweet_generator.py    # Tweet template engine
│   ├── scheduler.py          # Scheduling logic
│   ├── twitter_client.py     # Twitter API client
│   └── logger.py             # Logging configuration
├── templates/
│   └── tweets.json           # Tweet templates
├── logs/                     # Log files directory
├── data/                     # Runtime data (last tweet info)
├── .env                      # Your credentials (not in git)
├── .env.example              # Template for .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.8 or higher
- Twitter Developer Account with API access
- pip (Python package manager)

## Getting Twitter API Credentials

1. **Create a Twitter Developer Account**
   - Go to https://developer.twitter.com/
   - Sign up for a developer account
   - Complete the application process

2. **Create a Project and App**
   - Go to the Developer Portal: https://developer.twitter.com/en/portal/dashboard
   - Create a new Project
   - Create a new App within that project

3. **Set Up App Permissions**
   - Go to your App settings
   - Navigate to "User authentication settings"
   - Set permissions to "Read and Write"
   - Save changes

4. **Generate API Keys**
   - Go to "Keys and Tokens" tab
   - Generate/Regenerate:
     - API Key and Secret
     - Access Token and Secret
     - Bearer Token
   - **Save these immediately** - you won't be able to see them again!

## Installation

1. **Clone the repository**
```bash
   git clone <your-repo-url>
   cd twitter-bot
```

2. **Create a virtual environment** (recommended)
```bash
   python -m venv venv
   
   # On Linux/Mac:
   source venv/bin/activate
   
   # On Windows:
   venv\Scripts\activate
```

3. **Install dependencies**
```bash
   pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env with your credentials
   nano .env  # or use your preferred editor
```

5. **Configure your `.env` file**
```env
   TWITTER_API_KEY=your_api_key_here
   TWITTER_API_SECRET=your_api_secret_here
   TWITTER_ACCESS_TOKEN=your_access_token_here
   TWITTER_ACCESS_TOKEN_SECRET=your_access_token_secret_here
   TWITTER_BEARER_TOKEN=your_bearer_token_here
   
   TARGET_USERNAME=@username
   TWEET_SCHEDULE_DAY=monday
   TWEET_SCHEDULE_TIME=10:00
   LOG_LEVEL=INFO
```

## Usage

### Test Connection

Before running the bot, test your API credentials:
```bash
python -m src.main --test
```

Expected output:
```
✓ Connection test successful!
Connected as @your_username
```

### Send a Tweet Immediately

Test sending a tweet manually:
```bash
python -m src.main --now
```

This will immediately generate and post a tweet to your target user.

### Start the Scheduler

Run the bot continuously with automatic weekly tweets:
```bash
python -m src.main --schedule
```

The bot will:
- Start running continuously
- Send a tweet every week on the configured day and time
- Log all activities to the console and log files
- Continue running until stopped with Ctrl+C

### View Last Tweet

Check information about the last tweet sent:
```bash
python -m src.main --last
```

## Running as a Background Service

### Using Cron (Linux/Mac)

1. **Open crontab editor**
```bash
   crontab -e
```

2. **Add a cron job to run weekly** (example: every Monday at 0 10 * * 1 cd /path/to/twitter-bot && /path/to/venv/bin/python -m src.main --now >> /path/to/twitter-bot/logs/cron.log 2>&1)