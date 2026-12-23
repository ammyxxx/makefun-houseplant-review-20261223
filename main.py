"""Houseplant review entry: write the chosen verdict to entry.txt verbatim."""
import os as _os
from pathlib import Path as _Path

ENTRY_TEXT = "Rating: 2/5. Bought a moisture meter, never plugged it in, then watered me on Zoom for visibility. Next time you miss a quarterly check-in, I'm dropping a leaf live in your standup."


def emit_entry():
    target_dir = _Path(_os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
