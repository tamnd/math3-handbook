"""S15, Chapter 4, fig:sp-pascal.

The rows n = 0..5 of the triangle of Pascal, each number the sum of the two above it; the row n = 3 is shaded.
"""
from mhb.figlib import HALF, figure, style, tint

rows = [[1]]
for _ in range(5):
    r = rows[-1]
    rows.append([1] + [r[i] + r[i + 1] for i in range(len(r) - 1)] + [1])
assert rows[3] == [1, 3, 3, 1] and rows[5] == [1, 5, 10, 10, 5, 1]
W, H = 0.62, 0.5


@figure("s15-sp-pascal", size=(HALF, 1.9), alt="A triangle of numbers in six rows: 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1; 1 5 10 10 5 1. The row 1 3 3 1 is shaded. On the left the rows are marked n = 0 to n = 5.")
def pascal(c):
    top = 5 * H
    y3 = top - 3 * H
    c.rounded_rect(-2.0 * W, y3 - 0.2, 2.0 * W, y3 + 0.2, 0.12, color="accent", fill=tint("accent", 0.85))
    for n, r in enumerate(rows):
        y = top - n * H
        for i, v in enumerate(r):
            c.label(((i - n / 2) * W, y), str(v), pos="center", size="footnotesize")
        c.label((-3.7 * W, y), f"n = {n}", pos="center", size="scriptsize", color="muted")
