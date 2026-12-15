"""S20, Chapter 1, fig:npt-table (03-npt-differences.md).

The difference table of the tile numbers 1, 5, 13, 25, 41, 61 of the opening. Each number of a lower row stands
between the two numbers above it and is their difference. The first differences grow by 4, and the second
differences are all 4.
"""
from mhb.figlib import FULL, figure

row0 = [2 * n * n - 2 * n + 1 for n in range(1, 7)]
row1 = [b - a for a, b in zip(row0, row0[1:])]
row2 = [b - a for a, b in zip(row1, row1[1:])]
assert row0 == [1, 5, 13, 25, 41, 61] and row1 == [4, 8, 12, 16, 20] and row2 == [4, 4, 4, 4]

DX, DY = 1.2, 0.95
rows = [row0, row1, row2]
names = ["terms", "first differences", "second differences"]


@figure("s20-npt-table", size=(FULL * 0.85, 1.45), alt="A table of three rows in a staircase. The top row is 1, 5, 13, 25, 41, 61. The second row, the first differences, is 4, 8, 12, 16, 20, each number placed between the two numbers above it. The third row, the second differences, is 4, 4, 4, 4.")
def table(c):
    for r, row in enumerate(rows):
        y = -r * DY
        for i, v in enumerate(row):
            x = (i + r / 2) * DX
            c.label((x, y), str(v), pos="center", color="accent" if r == 2 else "ink")
            if r > 0:
                c.segment((x - DX / 2 + 0.12, y + DY - 0.28), (x - 0.08, y + 0.25), color="muted")
                c.segment((x + DX / 2 - 0.12, y + DY - 0.28), (x + 0.08, y + 0.25), color="muted")
        c.text((-0.9, y), names[r], pos="left", size="footnotesize")
