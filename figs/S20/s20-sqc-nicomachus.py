"""S20, Chapter 9, fig:sqc-nicomachus (04-sqc-cubes.md).

The odd numbers in rows: row k (k = 1..5) holds the k odd numbers from k^2 - k + 1 to k^2 + k - 1, centred, one unit
apart, rows 0.75 apart, on a band of alternating tint. At the right is the row sum k^3.
"""
from mhb.figlib import FULL, figure

N = 5
rows = [[k * k - k + 1 + 2 * j for j in range(k)] for k in range(1, N + 1)]
assert [sum(r) for r in rows] == [k ** 3 for k in range(1, N + 1)]
assert sum(rows, []) == list(range(1, 2 * 15, 2))
DY = 0.75


@figure("s20-sqc-nicomachus", size=(FULL * 0.75, 2.1), alt="The odd numbers in five rows, centred: 1; then 3, 5; then 7, 9, 11; then 13, 15, 17, 19; then 21, 23, 25, 27, 29. At the right of the rows are their sums: 1, 8, 27, 64 and 125, which are the cubes of 1 to 5.")
def nicomachus(c):
    for k, row in enumerate(rows, start=1):
        y = -(k - 1) * DY
        w = k / 2
        c.region([(-w, y - 0.3), (w, y - 0.3), (w, y + 0.3), (-w, y + 0.3)], color="accent",
                 k=0.6 if k % 2 else 0.85, edge="ink", width=0.4)
        for j, v in enumerate(row):
            c.label((j - (k - 1) / 2, y), str(v), pos="center", size="footnotesize")
        c.label((3.2, y), f"{k ** 3} = {k}^3", pos="right", size="footnotesize")
