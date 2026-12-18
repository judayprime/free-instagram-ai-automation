"""Upload rendered MP4 files to Cloudinary when free-tier credentials are supplied."""
from __future__ import annotations
import hashlib
import os
import requests
from pathlib import Path

def upload_video(path: Path) -> str:
    cloud = os.environ["CLOUDINARY_CLOUD_NAME"]
    key = os.environ["CLOUDINARY_API_KEY"]
    secret = os.environ["CLOUDINARY_API_SECRET"]
    timestamp = str(int(__import__("time").time()))
    params = {"timestamp":timestamp,"resource_type":"video"}
    to_sign = "&".join(f"{k}={v}" for k,v in sorted(params.items())) + secret
    signature = hashlib.sha1(to_sign.encode()).hexdigest()
    with path.open("rb") as video:
        response = requests.post(f"https://api.cloudinary.com/v1_1/{cloud}/video/upload",
            data={"api_key":key,"timestamp":timestamp,"signature":signature},
            files={"file":(path.name,video,"video/mp4")}, timeout=240)
    if not response.ok:
        raise RuntimeError(f"Cloudinary upload failed: {response.text[:500]}")
    url = response.json().get("secure_url")
    if not url or not url.startswith("https://"):
        raise RuntimeError("Media host did not return a public HTTPS URL.")
    return url
