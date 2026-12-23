#!/usr/bin/env python3
"""Cardamom Dust on a Cedar Workbench — beginner Santal 33-inspired perfume recipe."""

import os

TITLE = "Cardamom Dust on a Cedar Workbench"

# Fragrance concentrate ingredients, grams for a 100.00g batch.
# Listed in weighing order: base notes first, volatile cardamom last.
INGREDIENTS = [
    ("sandalwood accord", 5.50),
    ("ambroxan (ambrox)", 1.80),
    ("cedarwood oil", 2.50),
    ("leather accord", 1.20),
    ("papyrus accord", 0.80),
    ("iris/orris accord", 1.40),
    ("violet accord", 1.20),
    ("cardamom oil", 1.60),
]
PERFUMERS_ALCOHOL_G = 84.00

ENTRY = (
    "Cardamom Dust on a Cedar Workbench — beginner Santal 33-inspired perfume, "
    "100g batch (16% concentrate).\n"
    "Weigh base-first on a 0.01g scale, clean pipette per ingredient: "
    "sandalwood accord 5.50g, ambroxan (ambrox) 1.80g, cedarwood oil 2.50g, "
    "leather accord 1.20g, papyrus accord 0.80g, iris/orris accord 1.40g, "
    "violet accord 1.20g, cardamom oil 1.60g last (volatile top note). "
    "Don't exceed iris/violet — they turn powdery and bury the woods.\n"
    "Add perfumer's alcohol (SDA 40-B/ethanol, never rubbing alcohol/vodka) "
    "84.00g slowly; total 100.00g. Stir 2 min, funnel into a dark glass "
    "spray bottle, leave 1cm headspace, cap tight. Ambroxan dissolves "
    "slowly — warm the bottle in your hands and shake daily.\n"
    "Macerate 14 days cool and dark, cure 7 more after first test (21 total). "
    "Spray a paper strip first, then patch-test inner elbow for 24h; stop if red/itchy.\n"
    "Safety: flammable — ventilate, no flames. Avoid eyes/broken skin, do not "
    "ingest, keep from children/pets. Label with date and ingredients."
)


def validate() -> None:
    concentrate = round(sum(grams for _, grams in INGREDIENTS), 2)
    total = round(concentrate + PERFUMERS_ALCOHOL_G, 2)
    assert total == 100.00, f"batch must total 100.00g, got {total:.2f}g"
    percent = concentrate  # grams per 100g batch == percent
    assert 15.0 <= percent <= 18.0, f"concentrate {percent:.2f}% outside 15-18%"

    lowered = ENTRY.lower()
    for note in (
        "sandalwood", "cardamom", "iris", "violet",
        "ambrox", "leather", "papyrus", "cedar",
    ):
        assert note in lowered, f"missing note: {note}"
    for name, grams in INGREDIENTS:
        assert f"{grams:.2f}g" in ENTRY, f"missing gram amount for {name}"
    assert f"{PERFUMERS_ALCOHOL_G:.2f}g" in ENTRY
    assert "100.00g" in ENTRY
    for required in (
        "macerate", "cure", "patch-test", "flammable",
        "base-first", "clean pipette", "cardamom oil 1.60g last",
        "headspace", "paper strip",
    ):
        assert required in lowered, f"missing required term: {required}"
    assert len(ENTRY) <= 1000, f"ENTRY is {len(ENTRY)} chars, limit is 1000"


def main() -> None:
    validate()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
