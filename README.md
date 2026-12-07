# Gita for Today: automatic Instagram posting

Every day at 14:00 UTC (15:00 Berlin, 19:30 India) GitHub Actions posts the next reel from `poster/queue.json`
to Instagram through the official Instagram API, then marks it as posted.

- `videos/`: the reels, served publicly by GitHub Pages (Instagram downloads them from there)
- `poster/queue.json`: order and captions; add new reels at the end
- `poster/post_next.py`: posting script
- `.github/workflows/post.yml`: daily schedule (also runnable by hand, as a dry run by default)
- `.github/workflows/refresh-token.yml`: weekly token refresh

## Secrets and variables (Settings → Secrets and variables → Actions)
- Secret `IG_TOKEN`: access token from the Meta app dashboard
- Variable `IG_USER_ID`: the Instagram account ID (only for the never-expiring system-user token from "Unified login")
- Secret `GH_PAT` (optional, only for 60-day Instagram-login tokens): fine-grained GitHub token for this repo with "Secrets: read and write", so the weekly refresh can save the new token. Without it, regenerate `IG_TOKEN` every ~50 days.

## Pause posting
Actions → "Post next reel" → ⋯ → Disable workflow.
