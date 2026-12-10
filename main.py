#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
four billion years of pulling its tides, to /output/entry.txt.
"""
import os

ENTRY = "I've pulled your tides for four billion years, and your thanks is a flag, footprints, and a telescope aimed at my dark side."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
