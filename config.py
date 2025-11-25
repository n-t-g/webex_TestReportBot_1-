import os
from dotenv import load_dotenv

load_dotenv()

# Webex Bot Configuration
WEBEX_BOT_ACCESS_TOKEN = os.getenv("WEBEX_BOT_ACCESS_TOKEN")

# Webhook Configuration
WEBHOOK_NAME = "Meeting Ended Webhook"
WEBHOOK_RESOURCE = "meetings"
WEBHOOK_EVENT = "ended"

# Server Configuration
PORT = int(os.getenv("PORT", 5000))
