import os


ENTRY_TEXT = """Mahogany Ledger — an inspired-by Mahogany Teakwood recipe: 240 ml amber jar, 200 g pour

The ledger: 184 g wax + 16 g oil = 200 g, weighed first.

OILS — 16 g (8.0% load):
- 6 g mahogany — heart
- 5 g black teakwood — dry edge
- 3 g dark oak — base
- 2 g frosted lavender — cold dusting

POUR
1. Clean, dry 240 ml jar: press a CD-12 wick center on a wick sticker, clipped upright by a clothespin on the rim.
2. Melt 184 g soy wax chips in a double boiler to 75 °C, stir smooth; keep water out.
3. Cool to 55 °C; stir in all 16 g oil 2 minutes, steady, until no streaks; do not whip in air.
4. Pour at 50 °C, leaving 6 mm headspace; tap once to free air. Cure 10 days before the first light.

HOW IT SMELLS
Rich mahogany leads; black teakwood cuts dry; oak floors it; lavender fades cold underneath.

FIRST LIGHT & BURN SAFETY
Trim the wick to 6 mm before each light; let the first burn reach a full melt pool; cap each burn at 4 hours on a heat-safe plate — never leave the flame alone.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
