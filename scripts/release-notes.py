"""Print the CHANGELOG.md entry for one version, as the notes of its GitHub Release.

    python scripts/release-notes.py 1.0.13      # or v1.0.13
    python scripts/release-notes.py v1.0.13 > notes.md

The entry is the summary after "**1.0.13** —" followed by its bullets, up to the next version.
Exits with an error if CHANGELOG.md has no entry for that version, so a tag pushed without one
fails the release workflow instead of publishing empty notes.
"""
import re
import sys
from pathlib import Path

CHANGELOG = Path(__file__).resolve().parent.parent / "CHANGELOG.md"
HEADING = re.compile(r"^\*\*(\d+\.\d+\.\d+)\*\*\s*—\s*(.*)$")


def notes(version):
    lines = CHANGELOG.read_text(encoding="utf-8").splitlines()
    out = None
    for line in lines:
        m = HEADING.match(line)
        if m:
            if out is not None:
                break
            if m.group(1) == version:
                out = [m.group(2)]
            continue
        if out is not None:
            out.append(line)
    if out is None:
        sys.exit(f"CHANGELOG.md has no entry for {version}")
    # a blank line between the summary and the bullets, so Markdown renders it as its own paragraph
    return "\n\n".join([out[0], "\n".join(out[1:]).strip()]).strip() + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(notes(sys.argv[1].removeprefix("v")))
