#!/usr/bin/env python3
"""Write one beginner DIY perfume recipe inspired by Santal 33."""
import os

RECIPE = """Santal 33 at the Kitchen Table (100g)
Inspired by Santal 33, not an exact clone: creamy sandalwood, warm spice, powdery iris/violet, dry papyrus, cedar and soft leather.

You need a 0.1g scale, pipettes, gloves, glass bottle. Weigh (grams):
Perfumer's alcohol 78.0
Sandalwood oil/accord 6.0
Cedarwood Atlas oil 3.0
Cardamom oil 0.8
Iris/orris accord 2.0
Violet leaf accord 0.7
Ambroxan, 10% in alcohol 5.0
Leather accord 1.5
Papyrus/dry-grass accord 1.0
Iso E Super 2.0
Total: 100.0g

Mix: oils/accords first, alcohol last; cap, swirl till clear, label/date.
Macerate/cure: dark and cool 2-4 weeks, shake every few days; spice softens into wood. Filter via coffee paper if cloudy, then bottle.
Use: 1-2 sprays; warms up after 20 minutes.

Safety: patch-test on inner elbow for 24h before wearing; stop if irritated. Check each supplier's IFRA/usage limits and stay below the lowest. Flammable, keep from eyes/flames/children; avoid in pregnancy unless advised.
"""


def main():
    assert len(RECIPE) <= 1000, f"recipe too long: {len(RECIPE)} chars"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    print(f"Wrote {path}: {len(RECIPE)} chars")


if __name__ == "__main__":
    main()
