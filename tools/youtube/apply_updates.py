#!/usr/bin/env python3
"""
Set title, description, and privacyStatus=public for the 6 episodes of this
series, using an explicit, hand-confirmed video ID mapping (no fuzzy title
matching - see mcp-apps-series/tools/youtube for why that's unsafe on a
channel with many unrelated videos).

Video IDs below were confirmed via search.list(forMine=True, order='date')
on the @lifesciencesai channel immediately after upload.
"""

import argparse

from auth import get_youtube_client
from descriptions import load_all

# content json file -> confirmed YouTube video ID
VIDEO_ID_MAP = {
    "00.json": "_1CWcj1Lotw",  # 00 series overview
    "01.json": "T0Yh34a5Ma0",  # 01 ai augmented pipeline
    "02.json": "1pnKxwsk_PE",  # 02 protein structure molecule design
    "03.json": "mxQOpgrk6LE",  # 03 clinical trials regulation
    "04.json": "gNbVfo3HPrA",  # 04 who is building this
    "05.json": "OE5OSXf0Mp0",  # 05 limits what to watch
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    episodes = {ep["file"]: ep for ep in load_all()}
    youtube = get_youtube_client()

    for file, video_id in VIDEO_ID_MAP.items():
        ep = episodes[file]
        current = (
            youtube.videos()
            .list(part="snippet,status", id=video_id)
            .execute()["items"][0]
        )
        snippet = current["snippet"]
        status = current["status"]

        print(f"--- {video_id} ---")
        print(f"CURRENT title: {snippet['title']}")
        print(f"CURRENT privacy: {status['privacyStatus']}")
        print(f"CURRENT description ({len(snippet.get('description', ''))} chars)")
        print()
        print(f"NEW title: {ep['video_title']}")
        print("NEW privacy: public")
        print(f"NEW description ({len(ep['description'])} chars):")
        print(ep["description"])
        print()

        if args.apply:
            snippet["title"] = ep["video_title"]
            snippet["description"] = ep["description"]
            status["privacyStatus"] = "public"
            youtube.videos().update(
                part="snippet,status",
                body={"id": video_id, "snippet": snippet, "status": status},
            ).execute()
            print(f"UPDATED {video_id}\n")

    if not args.apply:
        print("Dry run only. Re-run with --apply to write these changes.")


if __name__ == "__main__":
    main()
