# KDC Marketing Team

Kath's AI marketing team for Kathryn Digital Co. It runs in the cloud through Claude Code, so it works from a phone and doesn't need a powerful computer.

## The team
- **Content Strategist** plans the week
- **Copywriter** writes hooks, captions, Reel scripts and carousels in Kath's voice
- **Video Editor** turns long videos and Lives into Reel clips and CapCut edit plans

Their shared rulebook (brand, audience, voice, hooks) is in `CLAUDE.md`. Update it whenever the brand changes.

## How to use it from your phone
1. Open the Claude app → **Code** tab → start a session on this repo.
2. Type one of these:
   - `/plan-week` + anything happening this week
   - `/write-post Tuesday` or `/write-post a Profile post about my 3-day break`
   - `/clip-video` after adding a transcript to `inbox/`
3. The team saves its work in `content/` and commits it, so you can read it on GitHub or in the session.

## Getting a transcript for the Video Editor
On YouTube, open your video → **…** (under the description) → **Show transcript** → copy it all. Paste it into a Claude Code session and ask it to save it to `inbox/`.

## Folders
- `inbox/`: raw material (transcripts, notes, small video files)
- `content/plans/`: weekly plans
- `content/posts/`: finished copy
- `content/video-plans/`: clip picks and edit plans
- `output/clips/`: rendered clips (not saved to GitHub)
- `scripts/clip_video.py`: cuts clips from a video file
