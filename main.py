#!/usr/bin/env python3
"""Entry for make.fun bounty: The Robot Vacuum's Funniest Excuse.

Writes a single line (at most 120 characters) in the voice of a robot
vacuum explaining why it missed a spot.
"""

import os

ENTRY = "That dust bunny stared me down through my sensor and said 'try it.' I docked myself out of respect."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
