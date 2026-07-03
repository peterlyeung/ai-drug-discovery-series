"""Build a YouTube title + description for each episode from its content/*.json."""

import json
import pathlib

CONTENT_DIR = pathlib.Path(__file__).parent.parent / "remotion-video" / "content"
REPO_URL = "https://github.com/peterlyeung/ai-drug-discovery-series"
SERIES_NAME = "AI in Drug Discovery"


def build_title(data: dict) -> str:
    num = data["id"].split("-", 1)[0]
    episode_title = "Series Overview" if num == "00" else data["title"]
    return f"{SERIES_NAME} — Episode {num}: {episode_title}"


def build_description(data: dict) -> str:
    title = data["title"]
    slides = data["slides"]

    subtitle = ""
    if slides and slides[0]["type"] == "title":
        subtitle = slides[0].get("subtitle", "")

    topics = [s["heading"] for s in slides if s.get("heading")]

    lines = [title]
    if subtitle:
        lines.append(subtitle)
    lines.append("")
    lines.append(f"Part of \"{SERIES_NAME}\", an overview course on how AI is used")
    lines.append("across the drug discovery pipeline — grounded in the state of")
    lines.append("the field as of mid-2026, sources included in the write-up.")

    if topics:
        lines.append("")
        lines.append("In this video:")
        for t in topics:
            lines.append(f"- {t}")

    lines.append("")
    lines.append(f"Full write-up + sources: {REPO_URL}")

    return "\n".join(lines)


def load_all():
    episodes = []
    for path in sorted(CONTENT_DIR.glob("*.json")):
        data = json.loads(path.read_text())
        episodes.append(
            {
                "file": path.name,
                "id": data["id"],
                "video_title": build_title(data),
                "description": build_description(data),
            }
        )
    return episodes


if __name__ == "__main__":
    for ep in load_all():
        print(f"=== {ep['file']} ({ep['id']}) ===")
        print("TITLE:", ep["video_title"])
        print()
        print(ep["description"])
        print(f"\n[{len(ep['description'])} characters]\n")
