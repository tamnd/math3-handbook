"""S20, Chapter 9, fig:sqc-differences (01-sqc-squares-guess.md).

The table of differences of P_n = 0, 1, 5, 14, 30, 55, 91, 140 (n = 0..7). Row r holds the r-th differences; each
number sits between the two numbers above it. The third differences are all 2 and sit on a tinted band.
"""
from mhb.figlib import FULL, figure

rows = [[sum(k * k for k in range(1, n + 1)) for n in range(8)]]
for _ in range(3):
    r = rows[-1]
    rows.append([r[i + 1] - r[i] for i in range(len(r) - 1)])
assert rows[1] == [k * k for k in range(1, 8)] and rows[2] == [3, 5, 7, 9, 11, 13] and rows[3] == [2] * 5
NAMES = [r"P_n", r"\text{differences}", r"\text{second}", r"\text{third}"]
DY = 0.75


@figure("s20-sqc-differences", size=(FULL * 0.85, 1.9), alt="A table of differences in four rows. The top row is 0, 1, 5, 14, 30, 55, 91, 140. The second row is the squares 1, 4, 9, 16, 25, 36, 49. The third row is the odd numbers 3, 5, 7, 9, 11, 13. The bottom row is 2, 2, 2, 2, 2, on a tinted band.")
def differences(c):
    yb = -3 * DY
    c.region([(1.5 - 0.45, yb - 0.3), (5.5 + 0.45, yb - 0.3), (5.5 + 0.45, yb + 0.3), (1.5 - 0.45, yb + 0.3)],
             color="accent", k=0.7)
    for r, row in enumerate(rows):
        y = -r * DY
        c.label((-1.0, y), NAMES[r], pos="left", size="footnotesize")
        for i, v in enumerate(row):
            c.label((i + r / 2, y), str(v), pos="center", size="footnotesize")
