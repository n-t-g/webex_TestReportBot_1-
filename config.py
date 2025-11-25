import os
from dotenv import load_dotenv

load_dotenv()

# Webex Bot Configuration (for sending messages)
WEBEX_BOT_ACCESS_TOKEN = os.getenv("WEBEX_BOT_ACCESS_TOKEN")

# Webex Integration Configuration (for OAuth - meeting access)
WEBEX_INT_CLIENT_ID = os.getenv("WEBEX_INT_CLIENT_ID")
WEBEX_INT_CLIENT_SECRET = os.getenv("WEBEX_INT_CLIENT_SECRET")

# OAuth Configuration
OAUTH_REDIRECT_URI = os.getenv("OAUTH_REDIRECT_URI", "https://bot.fimilab.eu/oauth/callback")
OAUTH_SCOPES = "meeting:schedules_read meeting:participants_read"

# Webhook Configuration
WEBHOOK_NAME = "Meeting Ended Webhook"
WEBHOOK_RESOURCE = "meetings"
WEBHOOK_EVENT = "ended"

# Server Configuration
PORT = int(os.getenv("PORT", 5000))

# Token storage file
TOKEN_STORAGE_FILE = os.getenv("TOKEN_STORAGE_FILE", "tokens.json")
