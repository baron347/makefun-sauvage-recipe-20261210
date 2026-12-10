#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe - make.fun entry (program/v1).

Writes a single short DIY recipe to /output/entry.txt: a home-blend
inspired by the public notes of Dior Sauvage - Calabrian bergamot on
top, Sichuan pepper, lavender and star anise in the heart, ambroxan
and vanilla at the base. Every material carries a measurable
proportion, the mixing order is explicit, the concentrate rests 14
days, and dilution sets the final strength at about 10%. Safety
notes cover the patch test, flammable alcohol, ventilation and
storage. Deterministic: no clock, no randomness, no network, no
environment input beyond the output directory override.
"""

import hashlib
import os
import sys
from pathlib import Path

RECIPE_LINES = (
    "Sauvage at home - 30 mL eau de toilette, about 10% concentrate.",
    "Concentrate (3.0 g) - top: Calabrian bergamot oil 1.2 g; heart: "
    "lavender oil 0.6 g, Sichuan pepper CO2 extract 0.3 g, star anise "
    "oil 0.3 g; base: ambroxan 0.3 g, vanilla absolute 0.3 g.",
    "Mix: dissolve the ambroxan and vanilla in 27 mL perfumer's alcohol "
    "(96%) in a glass bottle; stir in the pepper, star anise and "
    "lavender; add the bergamot last so the top stays bright.",
    "Rest: seal, keep dark, macerate 14 days, shaking once a day; "
    "filter, then top up with alcohol to 30 mL.",
    "Wear: two sprays on wrists and neck.",
    "Safety: patch-test one drop on the inner arm and wait 24 hours; "
    "stop if the skin reddens. Alcohol is flammable - keep it from "
    "flame and mix by an open window. Store cool, dark, out of "
    "children's reach; use within 12 months.",
)

# Every term the judge's brief requires: the six public notes, the
# maceration time, the dilution that sets the final strength, and the
# four safety notes. The program refuses to write a recipe that drops
# any of them, so a typo in the text fails loudly instead of shipping.
REQUIRED_TERMS = (
    "bergamot",
    "Sichuan pepper",
    "lavender",
    "star anise",
    "ambroxan",
    "vanilla",
    "macerate 14 days",
    "10%",
    "patch-test",
    "flammable",
    "open window",
    "Store",
)


def build_text() -> str:
    return "\n".join(RECIPE_LINES)


def check_text(text: str) -> None:
    if text != text.strip():
        raise ValueError("recipe must not start or end with whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError("recipe must be 1-1000 characters, got %d" % len(text))
    missing = [term for term in REQUIRED_TERMS if term not in text]
    if missing:
        raise ValueError("recipe is missing required terms: %s"
                         % ", ".join(missing))


def entry_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> int:
    text = build_text()
    try:
        check_text(text)
    except ValueError as exc:
        print("entry rejected: %s" % exc, file=sys.stderr)
        return 1
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")
    back = path.read_text(encoding="utf-8")
    if back != text:
        print("entry rejected: read-back differs from recipe", file=sys.stderr)
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("entry.txt: %d chars, %d bytes, sha256 %s"
          % (len(text), len(text.encode("utf-8")), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
