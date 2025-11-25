"""Webex Meeting API client using OAuth tokens."""

import requests

BASE_URL = "https://webexapis.com/v1"


def _get_headers(access_token: str) -> dict:
    """Get headers with OAuth token."""
    return {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }


def get_meeting_participants(meeting_id: str, access_token: str) -> list:
    """
    Get list of participants for a specific meeting.
    
    Args:
        meeting_id: The Webex meeting ID
        access_token: OAuth access token
        
    Returns:
        List of participant dictionaries
    """
    url = f"{BASE_URL}/meetingParticipants"
    params = {"meetingId": meeting_id}
    
    try:
        response = requests.get(url, headers=_get_headers(access_token), params=params)
        response.raise_for_status()
        data = response.json()
        return data.get("items", [])
    except requests.exceptions.RequestException as e:
        print(f"Error fetching participants: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        return []


def get_meeting_details(meeting_id: str, access_token: str) -> dict:
    """
    Get details of a specific meeting.
    
    Args:
        meeting_id: The Webex meeting ID
        access_token: OAuth access token
        
    Returns:
        Meeting details dictionary
    """
    url = f"{BASE_URL}/meetings/{meeting_id}"
    
    try:
        response = requests.get(url, headers=_get_headers(access_token))
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching meeting details: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        return {}


def create_meeting_webhook(name: str, target_url: str, resource: str, event: str, access_token: str) -> dict:
    """
    Create a webhook for meeting events using OAuth token.
    
    Args:
        name: Name of the webhook
        target_url: URL to receive webhook events
        resource: Resource type (e.g., 'meetings')
        event: Event type (e.g., 'ended')
        access_token: OAuth access token
        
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
        response = requests.post(url, headers=_get_headers(access_token), json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error creating webhook: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        return {}


def list_webhooks(access_token: str) -> list:
    """List all existing webhooks."""
    url = f"{BASE_URL}/webhooks"
    
    try:
        response = requests.get(url, headers=_get_headers(access_token))
        response.raise_for_status()
        return response.json().get("items", [])
    except requests.exceptions.RequestException as e:
        print(f"Error listing webhooks: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        return []


def delete_webhook(webhook_id: str, access_token: str) -> bool:
    """Delete a webhook by ID."""
    url = f"{BASE_URL}/webhooks/{webhook_id}"
    
    try:
        response = requests.delete(url, headers=_get_headers(access_token))
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"Error deleting webhook: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        return False


def list_meetings(access_token: str, from_date: str = None, to_date: str = None) -> list:
    """
    List meetings for the authenticated user.
    
    Args:
        access_token: OAuth access token
        from_date: Start date (ISO 8601 format)
        to_date: End date (ISO 8601 format)
        
    Returns:
        List of meeting dictionaries
    """
    url = f"{BASE_URL}/meetings"
    params = {}
    
    if from_date:
        params["from"] = from_date
    if to_date:
        params["to"] = to_date
    
    try:
        response = requests.get(url, headers=_get_headers(access_token), params=params)
        response.raise_for_status()
        return response.json().get("items", [])
    except requests.exceptions.RequestException as e:
        print(f"Error listing meetings: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        return []
