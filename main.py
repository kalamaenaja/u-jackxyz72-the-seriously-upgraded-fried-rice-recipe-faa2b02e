#!/usr/bin/env python3
"""Fried-rice bounty entry — a tiny publisher with a gate in front of it.

The design splits the job into two pieces that cannot be confused with
each other. The first piece is a validator: it reads the judged text and
refuses to go any further unless the text obeys the bounty limits — one
line, non-empty, at most a thousand characters. The second piece is a
publisher: once the text has passed the gate, it makes sure the target
directory exists and writes the text out as ``entry.txt``. The command
line entry point does nothing but connect the two: it parses the output
directory (defaulting to ``/output``), hands the text to the publisher,
and echoes the text so a human running it can see what was submitted.

Keeping validation ahead of the write matters because the text is the
whole submission. A file that is written first and checked later can
leave a bad entry sitting on disk; here a bad entry never reaches the
disk at all, and the failure is loud instead of silent.
"""

from __future__ import annotations

import argparse
from pathlib import Path

RECIPE = (
    "SMOKY GOCHUJANG-BUTTER FRIED RICE: 2 cups cold day-old rice. "
    "Sauce: 1 tbsp gochujang, 1 tbsp light soy, 1 tsp dark soy, 1 tsp honey, "
    "1 tsp rice vinegar, 1 tsp sesame oil. "
    "Protein: 150g diced chicken thigh. Veg: 80g sweetcorn, 60g peas. Egg: 2 eggs. "
    "Aromatics: 3 garlic cloves, 1 tbsp ginger, 1 chilli, spring onions. | "
    "Heat wok 2 min on high till smoking; fry chicken in 1 tbsp oil 3 min, set aside. "
    "Brown 1 tbsp butter, 30 sec; fry garlic, ginger, chilli 20 sec. "
    "Add rice, press flat, leave 90 sec to char; toss, repeat. "
    "Push aside, scramble eggs 40 sec, mix in. "
    "Pour sauce round the edges; toss 1 min on high. "
    "Fold in corn, peas, chicken; toss 30 sec. "
    "Rest 1 min; add spring onions. | "
    "Variations: (1) prawns + lime zest for chicken; "
    "(2) 1 tbsp miso + 1 tsp sriracha for gochujang. | "
    "Tips: (1) cold day-old rice only, warm rice steams and clumps. "
    "(2) Let rice sit flat to crisp and smoke, don't stir non-stop. "
    "(3) Sauce round the edges, never on top, so it caramelises, not soaks."
)

MAX_ENTRY_CHARS = 1000
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUT_DIR = Path("/output")


class EntryTextError(ValueError):
    """The judged text breaks one of the bounty limits."""


def check_entry_text(text: str) -> None:
    """Reject text that would not count as a valid entry."""
    if not text:
        raise EntryTextError("entry text is empty")
    if "\n" in text or "\r" in text:
        raise EntryTextError("entry text must be a single line")
    if len(text) > MAX_ENTRY_CHARS:
        raise EntryTextError(
            f"entry text is {len(text)} characters, over the {MAX_ENTRY_CHARS} limit"
        )


class EntryPublisher:
    """Validates the entry text, then writes it to a directory."""

    def __init__(self, text: str, out_dir: Path) -> None:
        self.text = text
        self.out_dir = out_dir

    def publish(self) -> Path:
        check_entry_text(self.text)
        self.out_dir.mkdir(parents=True, exist_ok=True)
        target = self.out_dir / ENTRY_FILENAME
        target.write_text(self.text + "\n", encoding="utf-8")
        return target


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Write the fried rice recipe entry to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=DEFAULT_OUT_DIR,
        help="directory that receives entry.txt (default: /output)",
    )
    return parser


def run(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    publisher = EntryPublisher(RECIPE, args.out_dir)
    publisher.publish()
    print(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
