#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line entry.

First-person pillow, specific times (2:17 and 3 a.m.), drool and a
punch-fluff as evidence, blanket and neck ache as witnesses.
Prints the line and writes /output/entry.txt, the file the scorer reads.
Entry prepared after the competition opened.
Revised in the competition window.
"""
import os
LINE = "At 2:17 a.m. I was under your head, absorbing drool and a 3 a.m. punch-fluff; ask the blanket and your neck ache."
def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()
