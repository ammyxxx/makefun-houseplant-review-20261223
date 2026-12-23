"""Entry: writes the final line verbatim to entry.txt under $OUTPUT_DIR (default /output)."""
import os
from pathlib import Path
ENTRY = 'He bought a moisture meter, ignored it for a month, then watered me during a Zoom call for the audience. Visibility: excellent. Care: performative.'
def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
if __name__ == "__main__":
    main()
