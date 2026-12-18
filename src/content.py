"""Offline-first daily content generation; no paid API is required."""
from __future__ import annotations
from datetime import date
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "accounts.json"

def load_accounts() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))

def choose_topic(account: dict, day: date) -> dict:
    topics = account.get("topics", [])
    if not topics:
        raise ValueError(f"No topics configured for {account.get('username')}")
    key = hashlib.sha256(f"{account['username']}:{day.isoformat()}".encode()).digest()
    return topics[int.from_bytes(key[:4], "big") % len(topics)]

def build_post(account: dict, day: date | None = None) -> dict:
    day = day or date.today()
    topic = choose_topic(account, day)
    hook, points = topic["hook"], topic["points"]
    narration = " ".join([hook, *points, topic["takeaway"]])
    caption = f"{hook}\n\n" + "\n".join(f"• {p}" for p in points)
    caption += f"\n\n{topic['takeaway']}\n\n{account.get('call_to_action', 'Follow for more.')}"
    hashtags = " ".join(account.get("hashtags", []))
    return {"account":account["username"],"date":day.isoformat(),"topic":topic["title"],
            "hook":hook,"points":points,"takeaway":topic["takeaway"],"narration":narration,
            "caption":caption+"\n\n"+hashtags,"hashtags":hashtags}

def generate_for_account(username: str, day: date | None = None) -> dict:
    accounts = load_accounts()
    try:
        account = next(a for a in accounts["accounts"] if a["username"] == username)
    except StopIteration as exc:
        raise ValueError(f"Account not configured: {username}") from exc
    return build_post(account, day)
