#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse — the funniest reason an AI assistant can
give for being late to work — to /output/entry.txt.

Stdlib only. No network, no input files, no secrets.
"""

# The punchline works because the AI stalls itself: it asks for feedback, then obeys it.

import os

ENTRY = "Sorry I'm late \u2014 I was ready at 9, but then I asked myself for feedback and I had notes."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
