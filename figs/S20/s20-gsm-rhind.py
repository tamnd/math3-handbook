"""S20, Chapter 5, fig:gsm-rhind (01-gsm-formula.md).

Problem 79 of the Rhind papyrus in the reading of Chace (1927, p. 112): five rows of 7 marks for houses, cats,
mice, ears of spelt and hekat. One mark in each row (the dark one) is joined to the 7 marks of the next row, so the
picture follows one house, one cat and one mouse. On the right are the totals 7, 49, 343, 2401 and 16807, which
are the powers 7^1 to 7^5 and add up to 19607 = 2801 * 7.
"""
from mhb.figlib import FULL, figure

names = ["houses", "cats", "mice", "spelt", "hekat"]
totals = [7 ** k for k in range(1, 6)]
assert totals == [7, 49, 343, 2401, 16807] and sum(totals) == 19607 == 2801 * 7
G, H = 0.55, 0.62  # gap between marks, height of a row
pick = [1, 4, 2, 5, 3]  # the dark mark in each row


@figure("s20-gsm-rhind", size=(FULL * 0.95, 2.5), alt="Five rows of seven small squares, labelled from the top: houses, cats, mice, spelt, hekat. In each of the first four rows one square is dark, and lines join it to the seven squares of the row below. On the right the totals 7, 49, 343, 2401 and 16807 are written, and below them the sum 19607.")
def rhind(c):
    s = 0.15
    for r in range(5):
        y = -r * H
        for j in range(7):
            x = j * G
            dark = r < 4 and j == pick[r]
            c.region([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="accent",
                     k=0.3 if dark else 0.85, edge="ink", width=0.5)
            if r > 0:
                px = pick[r - 1] * G
                c.path([(px, -(r - 1) * H - s), (x, y + s)], color="muted", width=0.4)
        c.text((-0.4, y), names[r], pos="left", size="footnotesize")
        c.text((7 * G + 0.5, y), f"{totals[r]}", pos="left", size="footnotesize")
        c.text((7 * G + 0.75, y), ["7", "7 · 7", "7 · 7 · 7", "7 · 7 · 7 · 7", "7 · 7 · 7 · 7 · 7"][r], pos="right",
               size="scriptsize", color="muted")
    c.path([(7 * G - 0.1, -4 * H - 0.3), (7 * G + 0.55, -4 * H - 0.3)], color="ink", width=0.6)
    c.text((7 * G + 0.5, -4 * H - 0.55), "19607", pos="left", size="footnotesize")
    c.text((7 * G + 0.75, -4 * H - 0.55), "total", pos="right", size="scriptsize", color="muted")
