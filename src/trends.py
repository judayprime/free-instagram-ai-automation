"""Fetch public Google Trends RSS signals; never treat headlines as verified facts."""
from __future__ import annotations
import re
import xml.etree.ElementTree as ET
from typing import Any
import requests

TRENDS_US_RSS = "https://trends.google.com/trending/rss?geo=US"

def _tokens(value: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", value.lower()) if len(w) > 2}

def parse_trends(xml_text: str, niche: str, limit: int = 8) -> list[dict[str, Any]]:
    root = ET.fromstring(xml_text)
    niche_words = _tokens(niche)
    found = []
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        if not title:
            continue
        title_words = _tokens(title)
        overlap = len(title_words & niche_words)
        found.append({"title": title, "niche_match": overlap, "source": "Google Trends US RSS"})
    found.sort(key=lambda x: (-x["niche_match"], x["title"].lower()))
    return found[:limit]

def fetch_trends_for_account(account: dict, timeout: int = 12) -> list[dict[str, Any]]:
    """Return relevant public search trends. Empty list means feed unavailable."""
    try:
        response = requests.get(TRENDS_US_RSS, timeout=timeout,
                                headers={"User-Agent": "FreeInstagramContentResearch/1.0"})
        response.raise_for_status()
        return parse_trends(response.text, account.get("niche", ""))
    except (requests.RequestException, ET.ParseError, ValueError):
        return []
