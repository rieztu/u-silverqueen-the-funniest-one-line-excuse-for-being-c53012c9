#!/usr/bin/env python3
"""Print the one excuse I would actually text when I am running late."""

import os
from pathlib import Path


def excuse() -> str:
    opening = "Sorry I'm late"
    mishap = "I found my keys straight away, got suspicious"
    payoff = "and spent ten minutes hunting for whatever I was obviously forgetting"
    return f"{opening} — {mishap}, {payoff}."


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
