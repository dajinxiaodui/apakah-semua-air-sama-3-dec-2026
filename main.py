"""Entry for make.fun competition u-coral-stork-91-apakah-semua-air-sama-09b3382a.

Writes a single line of text to <output dir>/entry.txt, deterministically,
with no network access and no randomness. The entry line is checked against
the kit gate before it is written.
"""

import os

# Creative choice: the joke is the price/status paradox - the same H2O is
# free from the tap yet sold dearer than petrol in a bottle, so the only
# thing that differs is the prestige ("gengsi"), not the water itself.
LINE = 'Tidak: air yang sama, tapi yang satu gratis dari keran dan yang satu dijual lebih mahal dari bensin — H2O-nya sama, gengsinya yang beda.'

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 140 characters, not only
    # whitespace - an entry outside the gate is never judged.
    assert 1 <= len(LINE) <= 140, f"gate is 1-140 characters; this line is {len(LINE)} characters"
    assert LINE.strip(), "entry must contain non-whitespace text (gate)"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify the file holds exactly the line, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line exactly"


if __name__ == "__main__":
    main()
