"""Cool Lavender, Warm Vanilla: an original Libre-inspired recipe.

Writes one beginner recipe (<=800 chars) to /output/entry.txt and
validates the gram total and every required note before writing.
"""
import os

# (layer, ingredient, grams) -- lavender bridges top and heart, as in Libre.
FORMULA = [
    ("Top", "lavender", 0.70),
    ("Top", "mandarin", 0.50),
    ("Top", "blackcurrant", 0.25),
    ("Top", "petitgrain", 0.30),
    ("Heart", "lavender", 0.40),
    ("Heart", "orange blossom", 0.45),
    ("Heart", "jasmine", 0.30),
    ("Base", "musk", 0.35),
    ("Base", "vanilla", 0.25),
    ("Base", "cedar", 0.20),
    ("Base", "ambergris accord", 0.10),
]
ALCOHOL_G = 16.20
TOTAL_G = 20.00

RECIPE = """Cool Lavender, Warm Vanilla (20g, Libre-inspired, original)
Cosmetic fragrance oils; synthetic musk/ambergris. Cool lavender opens
bright, white flowers soften it, vanilla-musk warms the dry-down.
Top: lavender 0.70g, mandarin 0.50g, blackcurrant 0.25g, petitgrain 0.30g.
Heart: lavender 0.40g, orange blossom 0.45g, jasmine 0.30g.
Base: musk 0.35g, vanilla 0.25g, cedar 0.20g, ambergris accord 0.10g.
Carrier: perfumer's alcohol 16.20g. Total 20.00g.
1) Tare a clean glass bottle on a 0.01g scale; weigh base, heart, then top.
2) Add alcohol, cap, swirl 1 minute until clear; label with the date.
3) Macerate 14 days dark; shake gently daily in week one, then rest 2 days.
4) Coffee-filter into a small spray bottle.
Patch test: 1 drop inside elbow, wait 24h; skip if red/itchy. Avoid eyes/flames."""


def validate() -> None:
    oils = round(sum(g for _, _, g in FORMULA), 2)
    assert abs(oils + ALCOHOL_G - TOTAL_G) < 0.001, (oils, ALCOHOL_G)
    text = RECIPE.lower()
    for _, name, grams in FORMULA:
        assert name.split()[0] in text, name
        assert f"{grams:.2f}g" in text, (name, grams)
    assert "patch test" in text and "macerate" in text
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)


def main() -> None:
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(f"wrote {len(RECIPE)} chars, {TOTAL_G:.2f}g total")


if __name__ == "__main__":
    main()
