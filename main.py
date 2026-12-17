#!/usr/bin/env python3
"""Pillow alibi entry, rebuilt during the open window.

The speaker is the pillow itself, giving times, drool, a fluffing
punch, and two witnesses who were present all night.
Revised in the competition window.
"""
import os

ENTRY_TEXT = "At 2:17 a.m. I was under your head, absorbing drool and a 3 a.m. punch-fluff; ask the blanket and your neck ache."
OUTPUT_PATH = "/output/entry.txt"


def check_length(text):
    if not 1 <= len(text) <= 160:
        raise ValueError(len(text))
    return text


def save_entry(text):
    folder = os.path.dirname(OUTPUT_PATH)
    os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def run():
    # Print first, then persist the identical checked text for scoring.
    checked = check_length(ENTRY_TEXT)
    print(checked)
    save_entry(checked)


if __name__ == "__main__":
    run()
