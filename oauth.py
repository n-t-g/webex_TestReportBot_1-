"""OAuth token management for Webex Integration."""

import json
import os
import time
import requests
from config import (
    WEBEX_INT_CLIENT_ID,
    WEBEX_INT_CLIENT_SECRET,
    OAUTH_REDIRECT_URI,
    OAUTH_SCOPES,
    TOKEN_STORAGE_FILE
)

WEBEX_AUTH_URL = "https://webexapis.com/v1/authorize"
WEBEX_TOKEN_URL = "https://webexapis.com/v1/access_token"


def get_authorization_url(state: str = "default") -> str:
    """
    Generate the OAuth authorization URL.
    
    Args:
        state: Optional state parameter for CSRF protection
        
    Returns:
        Authorization URL to redirect user to
    """
    params = {
        "client_id": WEBEX_INT_CLIENT_ID,
        "response_type": "code",
        "redirect_uri": OAUTH_REDIRECT_URI,
        "scope": OAUTH_SCOPES,
        "state": state
    }
    
    query_string = "&".join(f"{k}={v}" for k, v in params.items())
    return f"{WEBEX_AUTH_URL}?{query_string}"


def exchange_code_for_tokens(authorization_code: str) -> dict:
    """
    Exchange authorization code for access and refresh tokens.
    
    Args:
        authorization_code: The code received from OAuth callback
        
    Returns:
        Token response dictionary
    """
    payload = {
        "grant_type": "authorization_code",
        "client_id": WEBEX_INT_CLIENT_ID,
        "client_secret": WEBEX_INT_CLIENT_SECRET,
        "code": authorization_code,
        "redirect_uri": OAUTH_REDIRECT_URI
    }
    
    try:
        response = requests.post(WEBEX_TOKEN_URL, data=payload)
        response.raise_for_status()
        token_data = response.json()
        
        # Add expiry timestamp
        token_data["expires_at"] = time.time() + token_data.get("expires_in", 3600)
        
        return token_data
    except requests.exceptions.RequestException as e:
        print(f"Error exchanging code for tokens: {e}")
        return {}


def refresh_access_token(refresh_token: str) -> dict:
    """
    Refresh an expired access token.
    
    Args:
        refresh_token: The refresh token
        
    Returns:
        New token response dictionary
    """
    payload = {
        "grant_type": "refresh_token",
        "client_id": WEBEX_INT_CLIENT_ID,
        "client_secret": WEBEX_INT_CLIENT_SECRET,
        "refresh_token": refresh_token
    }
    
    try:
        response = requests.post(WEBEX_TOKEN_URL, data=payload)
        response.raise_for_status()
        token_data = response.json()
        
        # Add expiry timestamp
        token_data["expires_at"] = time.time() + token_data.get("expires_in", 3600)
        
        return token_data
    except requests.exceptions.RequestException as e:
        print(f"Error refreshing token: {e}")
        return {}


def save_tokens(user_id: str, token_data: dict):
    """
    Save tokens to storage file.
    
    Args:
        user_id: Unique identifier for the user
        token_data: Token response dictionary
    """
    tokens = load_all_tokens()
    tokens[user_id] = token_data
    
    with open(TOKEN_STORAGE_FILE, "w") as f:
        json.dump(tokens, f, indent=2)
    
    print(f"Tokens saved for user: {user_id}")


def load_all_tokens() -> dict:
    """Load all tokens from storage file."""
    if os.path.exists(TOKEN_STORAGE_FILE):
        try:
            with open(TOKEN_STORAGE_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}


def get_valid_token(user_id: str) -> str:
    """
    Get a valid access token for a user, refreshing if necessary.
    
    Args:
        user_id: Unique identifier for the user
        
    Returns:
        Valid access token or empty string
    """
    tokens = load_all_tokens()
    
    if user_id not in tokens:
        print(f"No tokens found for user: {user_id}")
        return ""
    
    token_data = tokens[user_id]
    
    # Check if token is expired (with 5 minute buffer)
    if token_data.get("expires_at", 0) < time.time() + 300:
        print(f"Token expired for user {user_id}, refreshing...")
        
        refresh_token = token_data.get("refresh_token")
        if not refresh_token:
            print("No refresh token available")
            return ""
        
        new_token_data = refresh_access_token(refresh_token)
        if new_token_data:
            save_tokens(user_id, new_token_data)
            return new_token_data.get("access_token", "")
        else:
            return ""
    
    return token_data.get("access_token", "")


def get_any_valid_token() -> str:
    """
    Get any valid access token from storage.
    Used when we need a token but don't know the specific user.
    
    Returns:
        Valid access token or empty string
    """
    tokens = load_all_tokens()
    
    for user_id in tokens:
        token = get_valid_token(user_id)
        if token:
            return token
    
    return ""


def get_user_info(access_token: str) -> dict:
    """
    Get user info from Webex API using access token.
    
    Args:
        access_token: Valid OAuth access token
        
    Returns:
        User info dictionary
    """
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get("https://webexapis.com/v1/people/me", headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error getting user info: {e}")
        return {}
