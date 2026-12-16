"""S20, Chapter 11, fig:igs-shift (02-igs-decimals.md).

Two rows of digits, 100x = 12.121212... on top and x = 0.121212... below, with the decimal points one under the
other. Each digit after the point sits in a box, and the equal digits of the two rows are joined by short lines.
The asserts check that 100x - x = 12 for x = 12/99 and that the digits of 12/99 repeat the block 12.
"""
from fractions import Fraction as Q

from mhb.figlib import FULL, figure

X = Q(12, 99)
assert 100 * X - X == 12 and X == Q(4, 33)
digits = []
rem = X
for _ in range(8):
    rem *= 10
    d = int(rem)
    digits.append(d)
    rem -= d
assert digits == [1, 2] * 4
TOP = ["1", "2", "."] + [str(d) for d in digits[:6]] + ["\\dots"]
BOT = ["0", "."] + [str(d) for d in digits[:6]] + ["\\dots"]
W = 0.6


@figure("s20-igs-shift", size=(FULL * 0.8, 1.6), alt="Two rows of digits. Top: 100x equals 12.121212 and so on. Bottom: x equals 0.121212 and so on, with the points one under the other. The digits after the point are the same in both rows and are joined by lines; under a line, 99x equals 12.")
def shift(c):
    # top row: digits 1, 2 then the point at index 2; bottom row: 0 at index 1 and the point at index 2
    for row, y, start in ((TOP, 1.2, 0), (BOT, 0.0, 1)):
        for k, t in enumerate(row):
            x = (start + k) * W
            if k >= (3 if row is TOP else 2) and t != "\\dots":
                c.region([(x - 0.24, y - 0.25), (x + 0.24, y - 0.25), (x + 0.24, y + 0.25), (x - 0.24, y + 0.25)],
                         color="accent", k=0.85, edge="muted", width=0.4)
            c.label((x, y), t, pos="center", size="small")
    for k in range(3, 9):
        c.segment((k * W, 0.3), (k * W, 0.9), color="muted", dash="dashed", width=0.5)
    c.label((-0.4, 1.2), "100x =", pos="left", size="small")
    c.label((-0.4, 0.0), "x =", pos="left", size="small")
    c.segment((-1.6, -0.45), (6.2, -0.45), color="ink", width=0.6)
    c.label((-0.4, -0.85), "99x =", pos="left", size="small")
    c.label((W, -0.85), "12", pos="center", size="small")
    c.text((6.4, 0.6), "the same digits cancel", pos="right", size="footnotesize")
