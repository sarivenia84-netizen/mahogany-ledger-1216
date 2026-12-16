import os


ENTRY = (
    "Mahogany Ledger — one 240 ml amber jar, 200 g pour\n"
    "\n"
    "Every number adds up: 184 g wax + 16 g oil = 200 g, weighed first.\n"
    "\n"
    "OILS — 16 g (8.0% load):\n"
    "- 6 g mahogany — the heart\n"
    "- 5 g black teakwood — a dry, sharp edge\n"
    "- 3 g dark oak — the base\n"
    "- 2 g frosted lavender — a cold dusting\n"
    "\n"
    "POUR\n"
    "1. Start with a clean, dry 240 ml jar. Press a CD-12 wick (tab down) center with a wick sticker; clip it upright to a clothespin across the rim.\n"
    "2. Melt 184 g soy wax chips in a double boiler to 75 °C, stirring until smooth; keep water out of the wax.\n"
    "3. Cool to 55 °C; stir in all 16 g oil a full 2 minutes, steady — do not whip in air.\n"
    "4. Pour at 50 °C, leaving about 6 mm headspace. Cure 10 days before the first light.\n"
    "\n"
    "HOW IT SMELLS\n"
    "Mahogany leads; teakwood cuts dry; oak holds the floor; lavender fades under the woods.\n"
    "\n"
    "FIRST LIGHT & BURN SAFETY\n"
    "Trim the wick to 6 mm before every light; let the first burn reach a full melt pool; cap each burn at 4 hours on a heat-safe plate — never leave the flame alone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
