#!/usr/bin/env python3
"""u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364 entry: second beat, compressed, revised."""
from pathlib import Path
PARTS=("Put the phone down; both sides are cold right now, and one more ", "scroll means I'm going flat and ruining your neck until Friday.")
def emit():
    out=Path("/output/entry.txt")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__":
    emit()
