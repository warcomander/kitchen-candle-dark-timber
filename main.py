"""Dark Timber No.1 — inspired-by Mahogany Teakwood candle recipe.

Writes the single entry text to /output/entry.txt for the grader.
Fragrance blend (grams): rich mahogany 6.0 + black teakwood 4.5
+ dark oak 3.0 + frosted lavender 1.5 = 15.0g in 185.0g soy wax
(200g candle, fragrance 8.1% of wax).
"""

import os
from pathlib import Path

ENTRY = (
    "Dark Timber No.1 — original inspired-by Mahogany Teakwood candle "
    "from its public notes only, not the proprietary formula. One 200g "
    "candle, heat-safe 240ml jar 7.5cm across; 0.1g scale + thermometer. "
    "Fragrance 15.0g: rich mahogany 6.0g, black teakwood 4.5g, dark oak "
    "3.0g, frosted lavender 1.5g. Soy container wax 185.0g (fragrance "
    "8.1% of wax). ECO-12 wick, tab stuck dead-centre. 1) Melt wax in a "
    "jug in simmering water to 85C/185F, never direct heat. 2) Off heat, "
    "stir fragrance in gently 2 minutes, no bubbles. 3) Cool to "
    "57C/135F, pour slowly to 6mm below rim, wick centred; set "
    "undisturbed 24h. 4) Cure lidded 14 days: rich mahogany + black "
    "teakwood lead, dark oak grounds them, frosted lavender cools the "
    "top. Sinkhole? Warm the set top briefly with a heat gun. First "
    "burn ~3h, until melt pool nears the edge. Safety: trim wick to "
    "6mm before every burn; never leave it lit unattended."
)


BLEND_GRAMS = {
    "rich mahogany": 6.0,
    "black teakwood": 4.5,
    "dark oak": 3.0,
    "frosted lavender": 1.5,
}
WAX_GRAMS = 185.0


def check_blend() -> None:
    fragrance = sum(BLEND_GRAMS.values())
    assert fragrance == 15.0
    assert WAX_GRAMS + fragrance == 200.0
    assert round(fragrance / WAX_GRAMS * 100, 1) == 8.1
    assert 1 <= len(ENTRY) <= 1000


def main() -> None:
    check_blend()
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
