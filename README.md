# Webex Meeting Participant Bot

A Webex bot that automatically sends you a report of meeting participants when a meeting ends.

## Features

- 📋 Automatic participant tracking when meetings end
- 📧 Sends detailed reports directly to the meeting host
- ⏰ Includes join/leave times for each participant
- 🔗 Webhook-based real-time notifications

## Prerequisites

- Python 3.8+
- A Webex Bot Access Token (create one at [developer.webex.com](https://developer.webex.com/my-apps))
- Cloudflare Tunnel (or ngrok for development)

## Production Setup

This bot is configured to run at **https://bot.fimilab.eu** via Cloudflare Tunnel.

### Quick Start

```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Start the bot server
python app.py

# 3. Register the webhook (first time only)
python setup_webhook.py https://bot.fimilab.eu
```

### Useful Commands

```bash
# Check tunnel status
sudo systemctl status cloudflared-webex-bot

# View tunnel logs
sudo journalctl -u cloudflared-webex-bot -f

# View bot application logs
tail -f /home/ntg/eeas/webex_TestReportBot_1-/cloudflared-bot.log

# Restart tunnel
sudo systemctl restart cloudflared-webex-bot

# Stop tunnel
sudo systemctl stop cloudflared-webex-bot

# Start tunnel
sudo systemctl start cloudflared-webex-bot

# List all Cloudflare tunnels
cloudflared tunnel list

# Test if bot is accessible
curl https://bot.fimilab.eu/
```

### Tunnel Configuration

| Item | Value |
|------|-------|
| Tunnel Name | `webex-bot-tunnel` |
| Tunnel ID | `449fa739-51df-45be-afe5-da63b101c59e` |
| Public URL | `https://bot.fimilab.eu` |
| Local Service | `http://127.0.0.1:5000` |
| Config File | `cloudflared-bot.yml` |
| Service Name | `cloudflared-webex-bot` |

---

## Development Setup

### 1. Clone and Install Dependencies

```bash
cd webex_TestReportBot_1-
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file (already done if you have your token):

```
WEBEX_BOT_ACCESS_TOKEN=your_bot_token_here
```

### 3. Start the Server

```bash
python app.py
```

### 4. Expose to Internet (Development with ngrok)

If not using Cloudflare Tunnel, you can use ngrok:

```bash
ngrok http 5000
```

Copy the HTTPS URL (e.g., `https://abc123.ngrok.io`)

### 5. Register the Webhook

```bash
python setup_webhook.py https://bot.fimilab.eu  # Production
# or
python setup_webhook.py https://abc123.ngrok.io  # Development with ngrok
```

## How It Works

1. The bot registers a webhook with Webex to listen for `meetings:ended` events
2. When a meeting ends, Webex sends a notification to your webhook
3. The bot fetches the meeting details and participant list
4. A formatted report is sent directly to the meeting host via Webex message

## Project Structure

```
webex_TestReportBot_1-/
├── .env                   # Environment variables (bot token)
├── .gitignore             # Git ignore file
├── requirements.txt       # Python dependencies
├── config.py              # Configuration settings
├── webex_client.py        # Webex API client functions
├── app.py                 # Main Flask application
├── setup_webhook.py       # Webhook registration script
├── setup_tunnel.sh        # Cloudflare tunnel setup script
├── cloudflared-bot.yml    # Cloudflare tunnel configuration
└── README.md              # This file
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/webhook` | POST | Webhook receiver for Webex events |

## Sample Report

When a meeting ends, the host receives a message like:

```
## 📋 Meeting Participant Report

### Meeting Details
- **Title:** Weekly Standup
- **Host:** host@example.com
- **Started:** 2025-11-25 10:00 UTC
- **Ended:** 2025-11-25 10:30 UTC
- **Total Participants:** 5

### Participants
1. **John Doe** (john@example.com)
   - Joined: 10:00 | Left: 10:30
2. **Jane Smith** (jane@example.com)
   - Joined: 10:02 | Left: 10:28
...
```

## Troubleshooting

### Bot not receiving events
- Ensure ngrok is running and the URL is correct
- Verify the webhook was created with `python -c "from webex_client import list_webhooks; print(list_webhooks())"`

### Authentication errors
- Check that your `WEBEX_BOT_ACCESS_TOKEN` is valid
- Ensure the token has the required scopes (meetings, messages)

### No participants in report
- Participant data may not be available for all meeting types
- The bot needs appropriate permissions to access meeting participant data

## License

MIT License
