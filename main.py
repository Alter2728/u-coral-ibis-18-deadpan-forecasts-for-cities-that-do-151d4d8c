"""Draft flaw: the forecast is only odd weather. Revision fix: give the city a deadpan civic complaint."""

import os
from pathlib import Path

TEXT = "Port Sable: 19°C, scattered dignity, with a 40% chance the lighthouse files for weekends off."


def main() -> None:
    text = TEXT.strip()
    assert text == TEXT
    assert "\n" not in text and "\r" not in text
    assert 1 <= len(text) <= 160
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
