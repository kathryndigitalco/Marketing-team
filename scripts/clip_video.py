#!/usr/bin/env python3
"""Cut a long video into short clips from a JSON list of start/end times.

Usage:
    python scripts/clip_video.py VIDEO CLIPS.json [--vertical] [--out output/clips]

CLIPS.json:
    [{"title": "clip-1-why-i-started", "start": "04:12", "end": "04:58"}]

Times can be SS, MM:SS or HH:MM:SS (decimals allowed). --vertical center-crops
to 9:16 at 1080x1920 for Reels/TikTok/Shorts. Needs ffmpeg on the PATH.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def to_seconds(value):
    if isinstance(value, (int, float)):
        return float(value)
    parts = str(value).strip().split(":")
    if not 1 <= len(parts) <= 3:
        raise ValueError(f"Bad time: {value!r}")
    total = 0.0
    for part in parts:
        total = total * 60 + float(part)
    return total


def safe_name(text):
    name = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return name[:60] or "clip"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("video")
    parser.add_argument("clips")
    parser.add_argument("--vertical", action="store_true", help="crop to 9:16 (1080x1920)")
    parser.add_argument("--out", default="output/clips")
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg isn't installed. Try: apt-get install -y ffmpeg  (or brew install ffmpeg)")

    video = Path(args.video)
    if not video.is_file():
        sys.exit(f"Video not found: {video}")

    clips = json.loads(Path(args.clips).read_text())
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    vf = ["scale=-2:1920", "crop=1080:1920"] if args.vertical else []
    made = []
    for i, clip in enumerate(clips, 1):
        start, end = to_seconds(clip["start"]), to_seconds(clip["end"])
        if end <= start:
            print(f"Skipping clip {i}: end is before start")
            continue
        target = out_dir / f"{i:02d}-{safe_name(clip.get('title', f'clip-{i}'))}.mp4"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start}", "-i", str(video),
               "-t", f"{end - start}"]
        if vf:
            cmd += ["-vf", ",".join(vf)]
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(target)]
        print(f"Cutting {target.name}  ({clip['start']} → {clip['end']})")
        subprocess.run(cmd, check=True)
        made.append(target)

    print(f"\nDone: {len(made)} clip(s) in {out_dir}/")


if __name__ == "__main__":
    main()
