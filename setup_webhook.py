#!/usr/bin/env python3
"""
Setup script to register the webhook with Webex.

Usage:
    python setup_webhook.py <public_url>
    
Example:
    python setup_webhook.py https://bot.fimilab.eu
"""

import sys
from config import WEBHOOK_NAME, WEBHOOK_RESOURCE, WEBHOOK_EVENT
from webex_client import (
    get_bot_info,
    create_webhook,
    list_webhooks,
    delete_webhook
)


def main():
    if len(sys.argv) < 2:
        print("Usage: python setup_webhook.py <public_url>")
        print("Example: python setup_webhook.py https://abc123.ngrok.io")
        sys.exit(1)
    
    public_url = sys.argv[1].rstrip("/")
    webhook_url = f"{public_url}/webhook"
    
    print("=" * 50)
    print("Webex Webhook Setup")
    print("=" * 50)
    
    # Verify bot authentication
    bot_info = get_bot_info()
    if not bot_info:
        print("❌ Failed to authenticate. Check your WEBEX_BOT_ACCESS_TOKEN.")
        sys.exit(1)
    
    print(f"✅ Authenticated as: {bot_info.get('displayName')}")
    
    # List and optionally remove existing webhooks
    print("\n📋 Checking existing webhooks...")
    existing_webhooks = list_webhooks()
    
    for webhook in existing_webhooks:
        if webhook.get("name") == WEBHOOK_NAME:
            print(f"   Found existing webhook: {webhook.get('id')}")
            print(f"   Removing...")
            delete_webhook(webhook.get("id"))
    
    # Create new webhook
    print(f"\n🔧 Creating webhook...")
    print(f"   Target URL: {webhook_url}")
    print(f"   Resource: {WEBHOOK_RESOURCE}")
    print(f"   Event: {WEBHOOK_EVENT}")
    
    webhook = create_webhook(
        name=WEBHOOK_NAME,
        target_url=webhook_url,
        resource=WEBHOOK_RESOURCE,
        event=WEBHOOK_EVENT
    )
    
    if webhook:
        print(f"\n✅ Webhook created successfully!")
        print(f"   ID: {webhook.get('id')}")
        print(f"   Name: {webhook.get('name')}")
        print(f"   Status: {webhook.get('status')}")
    else:
        print("\n❌ Failed to create webhook")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("Setup complete! Your bot is now listening for meeting events.")
    print("=" * 50)


if __name__ == "__main__":
    main()
