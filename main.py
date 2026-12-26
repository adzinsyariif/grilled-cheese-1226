#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese sandwich."""

from pathlib import Path

ENTRY = (
    "Mayo both outer sides of thick-cut sourdough, pile 90g grated sharp "
    "cheddar and Gruyere to the edges, cook low and slow 4 minutes per side "
    "so stray strands fry into a lacy skirt, then rest 1 minute."
)


def main() -> None:
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out_dir = Path(__file__).resolve().parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
