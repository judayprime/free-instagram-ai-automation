# Free Instagram AI Automation

Daily content and Reel-building project for:
- `watch.ai.work`
- `talkwithjakati`

## Implemented

- Account-specific topic banks, hooks, scripts, captions and hashtags.\n- Free Google Trends US RSS research signals ranked against each account niche (research suggestions only; not asserted as facts).
- Original 9:16 animated text-card Reels.
- Voice narration using Edge TTS (no API key; service availability is not guaranteed).
- FFmpeg video assembly.
- Official Instagram Login API publishing client.
- Optional Cloudinary upload adapter for public HTTPS video hosting.
- GitHub Actions schedules at 07:00 IST and 19:00 IST.
- Publishing is impossible from the scheduled draft workflow. A separate manual approval workflow is the only publishing route.

## Important truth about free AI

The pipeline now fetches public Google Trends US RSS signals and ranks candidates against each account niche. The current script writer still uses prepared topic banks and deterministic templates; trend titles are research suggestions, not automatically rewritten scripts or verified facts. It is not yet a Claude-powered daily writer. Claude Free is a chat product, not an unattended API, so GitHub Actions cannot call your Claude Free chat each day. No paid model is silently substituted. Edge TTS and GitHub-hosted runners are subject to availability and usage policies.

## Instagram without Facebook

Meta's Instagram Login API says a Facebook Page is not required and uses `graph.instagram.com` with `instagram_business_basic` and `instagram_business_content_publishing` permissions. You still need a Meta developer app and Instagram authorization. If developer registration asks you to create/use a Facebook account, stop; this project does not ask you to do that. See the [official Instagram API changelog](https://developers.facebook.com/docs/instagram/platform/instagram-api/changelog/).

## Run locally

Install FFmpeg, then:

```bash
python -m pip install -r requirements.txt
python -m src.main --dry-run
```

Rendered MP4s and JSON metadata are written to `output/`.

## Automated builds

GitHub Actions runs at 07:00 IST and 19:00 IST. Each scheduled run builds the relevant account's Reel and stores it as a downloadable workflow artifact for 7 days. It never publishes, regardless of repository variables or secrets.\n\n## Approval is required before every post\n\n1. Open the scheduled build in the [Actions tab](../../actions/workflows/daily.yml) and download its `instagram-reels-RUN_ID` artifact.\n2. Watch the Reel and inspect the matching JSON caption before approving.\n3. Open the **Approve and publish reviewed Reel** workflow in Actions, choose `approve`, enter the source build's numeric run ID, and select the matching account. Choosing `reject` ends without publishing.\n4. The approval workflow downloads that exact build artifact, checks that its account matches, then uploads and publishes it using the official Instagram API. It fails closed if credentials or hosting are missing.\n\nNo scheduled job can publish. Only a separate manual workflow dispatch with the explicit `approve` selection can publish. Approval applies to one account and one exact generated artifact; approve each Reel separately.

## Required for automatic publishing

Add these GitHub Actions secrets only after obtaining them through official account flows:

- `IG_USER_ID_WATCH_AI_WORK`
- `IG_ACCESS_TOKEN_WATCH_AI_WORK`
- `IG_USER_ID_TALKWITHJAKATI`
- `IG_ACCESS_TOKEN_TALKWITHJAKATI`
- `CLOUDINARY_CLOUD_NAME`
- `CLOUDINARY_API_KEY`
- `CLOUDINARY_API_SECRET`

Cloudinary is an optional public media host; check its current free-plan limits. Never put secrets in source files. Publishing is only possible through the separate approval workflow after the exact Reel is reviewed. Credentials alone never trigger a post.

## Content profile note

The initial account themes are defaults inferred from the handles, not user-confirmed niche definitions. Edit `config/accounts.json` to set the exact niches and topics before commercial use.
