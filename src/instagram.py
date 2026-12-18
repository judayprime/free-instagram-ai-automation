"""Publish Reels using the official Instagram Login API."""
from __future__ import annotations
import time
import requests

GRAPH = "https://graph.instagram.com/v23.0"

class InstagramPublishError(RuntimeError):
    pass

def publish_reel(user_id: str, token: str, video_url: str, caption: str) -> str:
    if not video_url.startswith("https://"):
        raise InstagramPublishError("Instagram media URL must be public HTTPS.")
    response = requests.post(f"{GRAPH}/{user_id}/media",
        data={"media_type":"REELS","video_url":video_url,"caption":caption,"share_to_feed":"true","access_token":token}, timeout=60)
    if not response.ok:
        raise InstagramPublishError(f"Container creation failed: {response.text[:500]}")
    container_id = response.json().get("id")
    if not container_id:
        raise InstagramPublishError("Instagram returned no media container ID.")
    for _ in range(30):
        status = requests.get(f"{GRAPH}/{container_id}", params={"fields":"status_code","access_token":token}, timeout=30)
        status.raise_for_status()
        code = status.json().get("status_code")
        if code == "FINISHED": break
        if code in ("ERROR", "EXPIRED"):
            raise InstagramPublishError(f"Instagram processing status: {code}")
        time.sleep(10)
    else:
        raise InstagramPublishError("Instagram media processing timed out.")
    result = requests.post(f"{GRAPH}/{user_id}/media_publish",
        data={"creation_id":container_id,"access_token":token}, timeout=60)
    if not result.ok:
        raise InstagramPublishError(f"Publishing failed: {result.text[:500]}")
    media_id = result.json().get("id")
    if not media_id: raise InstagramPublishError("Instagram did not confirm a published media ID.")
    return media_id
