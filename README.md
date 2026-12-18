# Free Instagram AI Automation

Automates a daily content pipeline for two Instagram Creator accounts:
- watch.ai.work
- talkwithjakati

## Important limitations (read first)

- Claude Free is a chat product, not an unattended API. It cannot independently wake up every day and run this GitHub Actions workflow. Use Claude Free interactively for planning/review, or choose a provider with a genuinely free API tier for scheduled text generation. Do not put a Claude login/session cookie in GitHub.
- GitHub Actions schedules are best-effort, not exact-time guarantees.
- Instagram publishing requires an eligible Instagram professional account, a Meta developer app, the correct Instagram Login publishing permissions, and a valid access token. This project does not bypass Meta approval or account restrictions.
- A hosted video URL is required by Instagram's publishing API. A separate media host/storage service may have limits or require setup.
- Video/image generation APIs often have quotas or paid plans. This project must not silently switch to a paid service.
- The workflow starts in dry-run mode. It will not publish until explicitly enabled and credentials are configured.

## Intended daily workflow

1. Generate a topic and script for each account.
2. Build a vertical Reel from licensed/owned visual assets, narration, captions and music (only assets you have rights to use).
3. Validate duration, aspect ratio, audio and caption metadata.
4. Publish through Meta's official Instagram API.
5. Record the result and avoid duplicate publishing.

## Current status

This repository is the safe starter scaffold. It does not yet have your API credentials or publishing configuration. No posts will be published by default.

## Setup

1. Create a Google AI Studio API key if you choose Gemini for scheduled text generation. Check the current free-tier limits before use. Claude Free does not provide an unattended API key.
2. Create/configure a Meta developer app and enable the Instagram API with Instagram Login. Confirm the current publishing permission requirements for your account.
3. Add GitHub Actions repository secrets only after those accounts and permissions are ready:
   - `GEMINI_API_KEY` (optional; only if using Gemini for scheduled text)
   - `IG_USER_ID_WATCH_AI_WORK`
   - `IG_ACCESS_TOKEN_WATCH_AI_WORK`
   - `IG_USER_ID_TALKWITHJAKATI`
   - `IG_ACCESS_TOKEN_TALKWITHJAKATI`
   - `PUBLIC_MEDIA_BASE_URL` (must serve the finished MP4 files over HTTPS)
4. Keep `PUBLISH_ENABLED=false` until a test build and a manual review pass.
5. Run the workflow manually in dry-run mode first.

Never commit API keys, access tokens, passwords, or private media.

## No-Facebook requirement

The intended integration is Meta's Instagram Login flow for professional Instagram accounts, not Facebook Login. If Meta's current onboarding requires a Facebook account for the developer app in your region/account, stop and reassess; do not create or use Facebook against the owner's requirement.

## Schedule target (Asia/Kolkata)

- watch.ai.work: 07:00 IST
- talkwithjakati: 19:00 IST

GitHub cron uses UTC: 01:30 UTC and 13:30 UTC are used to avoid the top-of-hour scheduling congestion. Verify actual run times in Actions.

## Development

```bash
python -m pip install -r requirements.txt
python -m src.main --dry-run
```
