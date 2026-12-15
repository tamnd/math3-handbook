"""S20, Chapter 3, fig:gau-staircase (02-gau-triangular.md).

(a) The staircase of T_6: column k (k = 1..6) has k dark unit squares from the bottom. The copy turned through half
a turn has 7 - k light squares on top of column k, and the two fill a rectangle of 6 columns and 7 rows.
(b) The staircase of T_6, dark, and above it the staircase of T_5, light, with 6 - k squares on column k: they fill
a 6 by 6 square.
"""
from mhb.figlib import FULL, figure

N = 6
a_dark = {(k - 1, j) for k in range(1, N + 1) for j in range(k)}
a_light = {(k - 1, j) for k in range(1, N + 1) for j in range(k, N + 1)}
assert len(a_dark) == len(a_light) == 21 and not a_dark & a_light
assert a_dark | a_light == {(x, y) for x in range(N) for y in range(N + 1)}
b_dark = a_dark
b_light = {(k - 1, j) for k in range(1, N + 1) for j in range(k, N)}
assert len(b_light) == 15 and not b_dark & b_light and b_dark | b_light == {(x, y) for x in range(N) for y in range(N)}


def cells(c, cs, k):
    for x, y in cs:
        c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent", k=k, edge="ink")


@figure("s20-gau-staircase", size=(FULL, 2.4), panels=2, alt="Left: a staircase of 21 dark squares, with 1 to 6 squares in its columns, and a light copy turned round on top of it; together they fill a rectangle 6 squares wide and 7 squares high. Right: the dark staircase of 21 squares and a light staircase of 15 squares above it fill a square of 6 by 6.")
def stairs(a, b):
    cells(a, a_dark, 0.45)
    cells(a, a_light, 0.88)
    a.brace((N, -0.15), (0, -0.15), "6", size="small")
    a.brace((-0.15, 0), (-0.15, N + 1), "7", size="small")
    a.caption = "$2T_6 = 6 \\cdot 7$"
    cells(b, b_dark, 0.45)
    cells(b, b_light, 0.88)
    b.brace((N, -0.15), (0, -0.15), "6", size="small")
    b.brace((-0.15, 0), (-0.15, N), "6", size="small")
    b.caption = "$T_6 + T_5 = 6^2$"
