"""Webex API client for meeting participant tracking."""

import requests
from config import WEBEX_BOT_ACCESS_TOKEN

BASE_URL = "https://webexapis.com/v1"

HEADERS = {
    "Authorization": f"Bearer {WEBEX_BOT_ACCESS_TOKEN}",
    "Content-Type": "application/json"
}


def get_meeting_participants(meeting_id: str) -> list:
    """
    Get list of participants for a specific meeting.
    
    Args:
        meeting_id: The Webex meeting ID
        
    Returns:
        List of participant dictionaries
    """
    url = f"{BASE_URL}/meetingParticipants"
    params = {"meetingId": meeting_id}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        data = response.json()
        return data.get("items", [])
    except requests.exceptions.RequestException as e:
        print(f"Error fetching participants: {e}")
        return []


def get_meeting_details(meeting_id: str) -> dict:
    """
    Get details of a specific meeting.
    
    Args:
        meeting_id: The Webex meeting ID
        
    Returns:
        Meeting details dictionary
    """
    url = f"{BASE_URL}/meetings/{meeting_id}"
    
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching meeting details: {e}")
        return {}


def send_message(room_id: str = None, person_email: str = None, text: str = "", markdown: str = None):
    """
    Send a message to a Webex room or person.
    
    Args:
        room_id: The room ID to send to (optional)
        person_email: Email of person to send direct message (optional)
        text: Plain text message
        markdown: Markdown formatted message (optional)
    """
    url = f"{BASE_URL}/messages"
    
    payload = {"text": text}
    
    if room_id:
        payload["roomId"] = room_id
    elif person_email:
        payload["toPersonEmail"] = person_email
    
    if markdown:
        payload["markdown"] = markdown
    
    try:
        response = requests.post(url, headers=HEADERS, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error sending message: {e}")
        return None


def get_bot_info() -> dict:
    """Get information about the bot."""
    url = f"{BASE_URL}/people/me"
    
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching bot info: {e}")
        return {}


def create_webhook(name: str, target_url: str, resource: str, event: str) -> dict:
    """
    Create a webhook for Webex events.
    
    Args:
        name: Name of the webhook
        target_url: URL to receive webhook events
        resource: Resource type (e.g., 'meetings')
        event: Event type (e.g., 'ended')
        
    Returns:
        Webhook details dictionary
    """
    url = f"{BASE_URL}/webhooks"
    
    payload = {
        "name": name,
        "targetUrl": target_url,
        "resource": resource,
        "event": event
    }
    
    try:
        response = requests.post(url, headers=HEADERS, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error creating webhook: {e}")
        return {}


def list_webhooks() -> list:
    """List all existing webhooks."""
    url = f"{BASE_URL}/webhooks"
    
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.json().get("items", [])
    except requests.exceptions.RequestException as e:
        print(f"Error listing webhooks: {e}")
        return []


def delete_webhook(webhook_id: str) -> bool:
    """Delete a webhook by ID."""
    url = f"{BASE_URL}/webhooks/{webhook_id}"
    
    try:
        response = requests.delete(url, headers=HEADERS)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"Error deleting webhook: {e}")
        return False
