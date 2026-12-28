"""G14, Chapter 11, fig:dgen-pascal. The rows 0 to 5 of Pascal's triangle, and the row 5 divided by 5."""

from math import comb

from mhb.figlib import FULL, figure

P = 5
ROWS = [[comb(n, i) for i in range(n + 1)] for n in range(P + 1)]
QUOT = [v // P for v in ROWS[P][1:-1]]
assert ROWS[P] == [1, 5, 10, 10, 5, 1] and QUOT == [1, 2, 2, 1]
assert all(v % P == 0 for v in ROWS[P][1:-1])
assert all(v % P for row in ROWS[:P] for v in row)

DX, DY = 1.3, 0.62
ALT = ("The rows 0 to 5 of Pascal's triangle. The last row is 1, 5, 10, 10, 5, 1, and its four inner numbers have a frame. "
       "Four arrows go down from them to the numbers 1, 2, 2, 1, the quotients by 5.")


@figure("g14-dgen-pascal", size=(FULL, 2.7), alt=ALT)
def pascal(c):
    for n, row in enumerate(ROWS):
        for i, v in enumerate(row):
            inner = n == P and 0 < i < P
            c.label(((i - n / 2) * DX, -n * DY), str(v), pos="center", color="series1" if inner else "ink")
        c.text((-4.6, -n * DY), f"row {n}", pos="right", size="footnotesize", color="muted")
    x, y = (P / 2 - 0.62) * DX, -P * DY
    c.path([(-x, y - 0.28), (x, y - 0.28), (x, y + 0.28), (-x, y + 0.28)], color="series1", width=0.8, closed=True)
    for i, v in enumerate(QUOT, 1):
        a = (i - P / 2) * DX
        c.arrow((a, y - 0.36), (a, y - 0.86), color="muted", width=0.8)
        c.label((a, y - 1.12), str(v), pos="center", color="series1")
    c.text((-4.6, y - 1.12), "divided by 5", pos="right", size="footnotesize", color="muted")
