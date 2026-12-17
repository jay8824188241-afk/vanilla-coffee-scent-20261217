#!/usr/bin/env python3
"""Velvet Bean & Vanilla Pod Simmer - a room-scent recipe entry.

The recipe is assembled from titled sections so each part (ingredients,
method, scent) can be audited before anything is written. A small gate
ledger checks length, required notes, and safety wording.
"""

import os
import sys

TITLE = "Velvet Bean & Vanilla Pod Simmer"

INGREDIENTS = (
    "For one room: 750 ml water; 18 g whole coffee beans, lightly cracked; "
    "1 vanilla pod (3 g), split and scraped; 6 g cocoa nibs; 2 green "
    "cardamom pods, crushed; 5 g orange peel, no pith; 1 tsp dark brown "
    "sugar; 1 pinch fine salt."
)

METHOD = (
    "1) Toast beans and cocoa in a dry pan on medium heat 90 seconds, "
    "shaking often, until fragrant, not smoking. "
    "2) Add the rest; hold at the barest simmer, never a boil, so vanilla "
    "stays creamy and coffee never turns harsh. "
    "3) Lid ajar, simmer 20 minutes, topping up to the starting level "
    "with hot water; rest off heat 5 minutes."
)

SCENT = (
    "Scent: soft roast in warm vanilla cream, cocoa below, cardamom "
    "lifting, orange at the edge - a quiet patisserie's first breath. "
    "Room scent only: do not apply to skin or drink; discard once cool."
)

SECTIONS = (TITLE, INGREDIENTS, METHOD, SCENT)
GATE_MIN, GATE_MAX = 1, 800


def build_entry() -> str:
    return "\n".join(SECTIONS) + "\n"


def audit(text: str) -> dict:
    """Gate ledger: size, substance, key notes, safety boundary."""
    checks = {
        "characters": len(text),
        "within_gate": GATE_MIN <= len(text) <= GATE_MAX,
        "not_blank": bool(text.strip()),
        "has_vanilla": "vanilla" in text.lower(),
        "has_coffee": "coffee" in text.lower(),
        "room_only": "Room scent only" in text,
        "no_skin_use": "do not apply to skin" in text,
    }
    checks["passed"] = all(
        value for key, value in checks.items() if key != "characters"
    )
    return checks


def main(argv: list[str]) -> int:
    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"
    entry = build_entry()
    report = audit(entry)
    if not report["passed"]:
        print(f"gate audit failed: {report}", file=sys.stderr)
        return 1
    folder = os.path.dirname(os.path.abspath(destination))
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    print(f"wrote {destination}: {report['characters']} characters, gate ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
