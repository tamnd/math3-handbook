"""D15, Chapter 3, fig:hash-months. The twelve names of the months in a table of 13 cells, with the rule of
ex:hash-months: the cell of a word is the sum of its letters (a = 1, ..., z = 26) mod 13.

The program checks that only 6 of the 13 cells are used, that the largest cell holds 3 names, and that 7 pairs of
names share a cell, against 66/13 (about 5.08) for a random function.
"""

from fractions import Fraction

from mhb.figlib import figure, style, tint

MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
          "november", "december"]
CELLS = {i: [] for i in range(13)}
for w in MONTHS:
    CELLS[sum(ord(ch) - ord("a") + 1 for ch in w) % 13].append(w)
assert sum(1 for v in CELLS.values() if v) == 6 and max(len(v) for v in CELLS.values()) == 3
assert sum(len(v) * (len(v) - 1) // 2 for v in CELLS.values()) == 7
assert Fraction(66, 13) == Fraction(12 * 11 // 2, 13)
assert CELLS[0] == ["may", "october"] and CELLS[3] == ["july", "november", "december"]

ALT = ("A row of 13 square cells numbered 0 to 12 from left to right. Above each cell stand the first three "
       "letters of the months that the rule puts there. Cell 0 holds may and october, cell 3 holds july, november "
       "and december, cell 4 holds march and april, cell 5 holds february, cell 11 holds june and august, and cell "
       "12 holds january and september. The other seven cells are empty and white; the six used cells are shaded.")

W = 1.0


@figure("d15-hash-months", size=(4.25, 1.7), aspect="equal", alt=ALT)
def draw(c):
    for i in range(13):
        x = i * W
        used = bool(CELLS[i])
        c.polygon([(x, 0), (x + W, 0), (x + W, W), (x, W)], fill=tint("accent", 0.7) if used else None,
                  color="ink", width=style.AXIS)
        c.label((x + W / 2, 0), str(i), pos="below", size="footnotesize", gap=2)
        for j, w in enumerate(CELLS[i]):
            c.text((x + W / 2, W + 0.15 + 0.62 * j), w[:3], pos="above", size="scriptsize", gap=0)
