"""Safe starter entry point for the Instagram automation pipeline."""
from __future__ import annotations

import argparse
import os
import sys

ACCOUNTS = ("watch.ai.work", "talkwithjakati")


def validate_environment() -> list[str]:
    problems: list[str] = []
    if not os.getenv("GEMINI_API_KEY"):
        problems.append("GEMINI_API_KEY is not configured (scheduled AI text generation unavailable).")
    for account, suffix in (
        ("watch.ai.work", "WATCH_AI_WORK"),
        ("talkwithjakati", "TALKWITHJAKATI"),
    ):
        if not os.getenv(f"IG_USER_ID_{suffix}"):
            problems.append(f"Missing IG_USER_ID for {account}.")
        if not os.getenv(f"IG_ACCESS_TOKEN_{suffix}"):
            problems.append(f"Missing Instagram access token for {account}.")
    if not os.getenv("PUBLIC_MEDIA_BASE_URL"):
        problems.append("PUBLIC_MEDIA_BASE_URL is missing; Instagram needs a publicly reachable media URL.")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Never publish; validate setup only.")
    args = parser.parse_args()

    print("Free Instagram AI Automation — safe starter")
    print("Target accounts:", ", ".join(ACCOUNTS))
    problems = validate_environment()
    if problems:
        print("\nSetup still required:")
        for problem in problems:
            print(f"- {problem}")
        print("\nNo content was generated and nothing was published.")
        return 0

    publish_enabled = os.getenv("PUBLISH_ENABLED", "false").lower() == "true"
    dry_run = args.dry_run or os.getenv("DRY_RUN", "true").lower() == "true"
    if dry_run or not publish_enabled:
        print("Credentials are present, but publishing remains disabled.")
        print("No post was published.")
        return 0

    print("Publishing pipeline is not implemented yet; refusing to claim success.")
    print("Disable publishing until media generation, public hosting and API publishing are implemented and tested.")
    return 2


if __name__ == "__main__":
    sys.exit(main())
