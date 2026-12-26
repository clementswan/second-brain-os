#!/usr/bin/env python3
"""Create a new vault. Refuse existing directories."""
import argparse
from pathlib import Path

FOLDERS = {
    "00 Inbox": "Capture quick thoughts here. Review daily.",
    "10 Sources": "Keep original material unchanged. Cite its stable ID.",
    "20 Knowledge": "Link ideas from topic menus. Separate evidence from interpretation.",
    "20 Knowledge/Ideas": "Use one claim per note. Link the evidence and a related idea.",
    "40 Projects": "Give each approved project a brief, backlog and dated log.",
    "50 People and Organizations": "Use one private record per person or organization. Cite dated facts.",
    "60 Responsibilities and Areas": "Record each ongoing duty, its standard and review interval.",
    "70 Decisions and Reviews": "Record choices, alternatives and reasons to reconsider.",
    "90 Archive": "Keep inactive records here with their IDs.",
    "99 System": "Separate private context from blank templates and operating rules.",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    root = parser.parse_args().directory
    root.mkdir()
    for name, purpose in FOLDERS.items():
        folder = root / name
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "Start Here.md").write_text(
            f"---\nshare: personal\n---\n\n# {folder.name}\n\n{purpose}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
