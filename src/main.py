"""Daily two-account Instagram content pipeline."""
from __future__ import annotations
import argparse
import json
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from src.content import generate_for_account, load_accounts
from src.render import build_reel
from src.trends import fetch_trends_for_account

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
load_dotenv(ROOT / ".env")

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--account", choices=["watch.ai.work","talkwithjakati","all"], default="all")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--no-render", action="store_true")
    args = parser.parse_args()
    accounts = load_accounts()["accounts"]
    selected = accounts if args.account == "all" else [a for a in accounts if a["username"] == args.account]
    publish_enabled = os.getenv("PUBLISH_ENABLED","false").lower() == "true"
    dry_run = args.dry_run or os.getenv("DRY_RUN","true").lower() == "true"
    OUT.mkdir(exist_ok=True)
    for account in selected:
        username = account["username"]
        trends = fetch_trends_for_account(account)
        trend_path = OUT / (username.replace(".", "_") + "_trend_research.json")
        trend_path.write_text(json.dumps({
            "account": username,
            "niche": account.get("niche", ""),
            "source": "Google Trends US public RSS",
            "note": "Search-interest signals only; verify facts before making claims.",
            "candidates": trends
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\\n[{username}] trend candidates: {len(trends)} (research only; not auto-asserted)")
        for item in trends[:5]:
            print(f"  - {item['title']} (niche match: {item['niche_match']})")
        post = generate_for_account(username)
        print(f"\\n[{username}] {post['topic']}")
        print(post["caption"])
        if args.no_render:
            continue
        video = build_reel(post, account.get("voice","en-IN-NeerjaNeural"))
        print(f"Rendered Reel: {video}")
        if not publish_enabled or dry_run:
            print("DRY RUN: not uploaded and not published.")
            continue
        suffix = "WATCH_AI_WORK" if username == "watch.ai.work" else "TALKWITHJAKATI"
        user_id, token = os.getenv(f"IG_USER_ID_{suffix}",""), os.getenv(f"IG_ACCESS_TOKEN_{suffix}","")
        if not user_id or not token:
            raise RuntimeError(f"Missing Instagram Login credentials for {username}.")
        from src.media_host import upload_video
        from src.instagram import publish_reel
        video_url = upload_video(video)
        media_id = publish_reel(user_id,token,video_url,post["caption"])
        print(f"INSTAGRAM PUBLISHED: {username} media_id={media_id}")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"PIPELINE FAILED: {exc}",file=sys.stderr)
        raise SystemExit(1)
