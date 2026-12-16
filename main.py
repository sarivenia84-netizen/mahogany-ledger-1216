"""Write the SPEC v4 kitchen candle entry."""

import os


ENTRY = """Mahogany Ledger — one 240 ml amber jar, 200 g pour

Every number below adds up: 184 g wax + 16 g oil = 200 g, weighed before anything touches heat.

OILS — 16 g (8.0% load), four small cups on the scale:
- 6 g mahogany — the heart, loud and warm
- 5 g black teakwood — a dry, sharp edge across it
- 3 g dark oak — the floor underneath
- 2 g frosted lavender — a cold dusting over the woods

POUR
1. Melt 184 g soy wax chips to 75 °C, stirred until smooth — no solid bits left.
2. Cool to 55 °C; stir in all 16 g oil for a full 2 minutes, steady — do not whip in air.
3. Center a CD-12 wick (tab down) in the 240 ml jar; pour at 50 °C, leaving about 6 mm headspace.
4. Cure 10 days before the first light.

HOW IT SMELLS
Mahogany leads cold and hot; teakwood cuts it dry; oak holds the bottom; lavender sits loudest before lighting, then fades under the woods.

BURN SAFETY
Trim the wick to 6 mm before every light and cap each burn at 4 hours on a heat-safe plate — never leave the flame alone.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
