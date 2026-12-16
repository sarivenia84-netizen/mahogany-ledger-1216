"""Write the SPEC v5 kitchen candle entry (v4 + wick set & double-boiler steps)."""

import os


ENTRY = """Mahogany Ledger — one 240 ml amber jar, 200 g pour

Every number adds up: 184 g wax + 16 g oil = 200 g, weighed before anything touches heat.

OILS — 16 g (8.0% load):
- 6 g mahogany — the heart
- 5 g black teakwood — a dry, sharp edge
- 3 g dark oak — the floor underneath
- 2 g frosted lavender — a cold dusting

POUR
1. Press a CD-12 wick (tab down) center with a wick sticker; clip it upright to a clothespin across the rim.
2. Melt 184 g soy wax chips in a double boiler to 75 °C, stirring until smooth — no solid bits; keep water out of the wax.
3. Cool to 55 °C; stir in all 16 g oil a full 2 minutes, steady — do not whip in air.
4. Pour at 50 °C, leaving about 6 mm headspace. Cure 10 days before the first light.

HOW IT SMELLS
Mahogany leads hot and cold; teakwood cuts it dry; oak holds the bottom; lavender fades under the woods once lit.

BURN SAFETY
Trim the wick to 6 mm before every light and cap each burn at 4 hours on a heat-safe plate — never leave the flame alone."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
