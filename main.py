"""Entry for the make.fun bounty 'BTC Tomorrow: Sharpest Price Call Wins' (v3).

The program writes a one-to-two-sentence BTC call for tomorrow
(9 December 2026, FOMC day) to entry.txt in the output directory.
The text is fixed, so every run produces byte-identical output.

Live figures at build time (Kraken, 8 December 2026 ~16:46 UTC):
BTC spot $46,426; 24h low $46,180, high $48,250; last six hourly
closes 47,842 / 47,615 / 47,621 / 46,680 / 46,357 / 46,419, a
sharp drop in the last three hours now basing just above the 24h
low; hourly volatility 0.58%, daily about 2.8%. The FOMC decision
and 2027 dot plot land 9 Dec at 19:00 UTC.

This v3 re-anchors the standing v2 (ranked 16 of 2,885 in round 2),
whose $46,150 close zone price has already reached a day early.
Levels are derived from spot, the visible lows and volatility; the
method and the swap gate are documented in grade.md.
"""

import os

ENTRY_PARTS = [
    "Tomorrow, 9 Dec, BTC holds $46,180-$47,050 into the 19:00 UTC ",
    "FOMC, where the priced 25bp hike passes quietly but hawkish ",
    "2027 dots lift yields and the dollar, break $46,180 ",
    "and run stops through $45,868 to $45,320 by 20:30 UTC before ",
    "a short-covering close at $45,910. ",
    "Dead on any hourly close above $47,621, the breakdown shelf.",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 400

REQUIRED_FRAGMENTS = [
    "Tomorrow, 9 Dec, BTC",
    "$46,180-$47,050",
    "19:00 UTC FOMC",
    "hawkish 2027 dots",
    "$45,320",
    "$45,910",
    "Dead on any hourly close above $47,621",
]


def validate(text):
    """Check the entry against the gate and the judge brief.

    The gate wants UTF-8 text of 1 to 400 characters that is not
    only whitespace. The brief wants one or two sentences naming
    tomorrow's BTC move, one key catalyst and an exact invalidation
    level, so the sentence count and the required fragments (the
    pre-FOMC range, the timed catalyst, the flush low, the close
    and the hourly-close invalidation) are checked here too.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay in one paragraph")
    sentences = [part for part in text.split(". ") if part.strip()]
    if len(sentences) != 2:
        raise ValueError("entry must be exactly two sentences")
    if text.count("$") < 5:
        raise ValueError("call must carry its full ladder of levels")
    if "maybe" in text or "could" in text:
        raise ValueError("call must not hedge its levels")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    if not text.endswith("the breakdown shelf."):
        raise ValueError("entry must close with the invalidation")
    return text


def main():
    text = validate(ENTRY)
    if len(text) != 330:
        raise ValueError("v3 is tuned to 330 of the 400-character budget")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
