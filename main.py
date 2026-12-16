from pathlib import Path


ENTRY = (
    "Mahogany Ledger — one 240 ml amber jar, 200 g pour\n"
    "\n"
    "Every number adds up: 184 g wax + 16 g oil = 200 g, weighed before anything touches heat.\n"
    "\n"
    "OILS — 16 g (8.0% load):\n"
    "- 6 g mahogany — the heart\n"
    "- 5 g black teakwood — a dry, sharp edge\n"
    "- 3 g dark oak — the floor underneath\n"
    "- 2 g frosted lavender — a cold dusting\n"
    "\n"
    "POUR\n"
    "1. Press a CD-12 wick (tab down) center with a wick sticker; clip it upright to a clothespin across the rim.\n"
    "2. Melt 184 g soy wax chips in a double boiler to 75 °C, stirring until smooth — no solid bits; keep water out of the wax.\n"
    "3. Cool to 55 °C; stir in all 16 g oil a full 2 minutes, steady — do not whip in air.\n"
    "4. Pour at 50 °C, leaving about 6 mm headspace. Cure 10 days before the first light.\n"
    "\n"
    "HOW IT SMELLS\n"
    "Mahogany leads hot and cold; teakwood cuts it dry; oak holds the bottom; lavender fades under the woods once lit.\n"
    "\n"
    "BURN SAFETY\n"
    "Trim the wick to 6 mm before every light and cap each burn at 4 hours on a heat-safe plate — never leave the flame alone."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
