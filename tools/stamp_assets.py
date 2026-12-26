#!/usr/bin/env python3
"""Stamp the compiled stylesheet URL with a content hash.

Pages are generated before Tailwind runs, so the hash has to be written in a
third pass. Without it, browsers can hold a heuristic-cached stylesheet and
render new markup with old CSS after a rebuild.
"""

from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CSS = ROOT / "assets" / "tailwind.css"
PATTERN = re.compile(r"/assets/tailwind\.css(?:\?v=[0-9a-f]+)?")


def main():
    version = sha256(CSS.read_bytes()).hexdigest()[:10]
    stamped = f"/assets/tailwind.css?v={version}"
    changed = 0

    folders = ("", "industries/", "guides/", "compare/", "integrations/", "calls/", "drafts/**/")
    for page in sorted(p for folder in folders for p in ROOT.glob(folder + "*.html")):
        text = page.read_text()
        updated = PATTERN.sub(stamped, text)
        if updated != text:
            page.write_text(updated)
            changed += 1

    print(f"stamped {changed} pages with {stamped}")


if __name__ == "__main__":
    main()
