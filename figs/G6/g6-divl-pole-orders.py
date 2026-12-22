"""G6, Chapter 5, fig:divl-pole-orders. The functions x^i y^j on y^2 = x^5 - 1 with the orders 2i + 5j of their poles.

The points (i, j) with 0 <= i <= 5 and j = 0, 1. The number above a point is 2i + 5j, and the function is below it.
The slanted line is 2i + 5j = 7. The program checks that exactly six points lie on it or to its left, that all the
orders in the picture are different, and that they are the integers 0 to 11 without 1 and 3, and 13.
"""

from mhb.figlib import FULL, figure

PTS = [(i, j) for j in (0, 1) for i in range(5 + (j == 0))]
ORDER = {p: 2 * p[0] + 5 * p[1] for p in PTS}
IN = [p for p in PTS if ORDER[p] <= 7]
assert sorted(IN) == [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (3, 0)]
assert sorted(ORDER.values()) == [0, 2, 4, 5, 6, 7, 8, 9, 10, 11, 13]

ALT = ("Two rows of points. The lower row has the functions 1, x, x squared to x to the fifth with the numbers 0, 2, "
       "4, 6, 8, 10. The upper row has y, x y, to x to the fourth y with the numbers 5, 7, 9, 11, 13. A slanted "
       "line goes through the point x y and between x cubed and x to the fourth. The six points on it and to its "
       "left are filled, and the others are hollow.")


def name(i, j):
    x = "" if i == 0 else "x" if i == 1 else f"x^{i}"
    return (x + (r" \, y" if x and j else "y" if j else "")) or "1"


@figure("g6-divl-pole-orders", size=(FULL * 0.85, 1.75), alt=ALT)
def plot(c):
    f = lambda j: (7 - 5 * j) / 2
    c.segment((f(1.42), 1.42), (f(-0.1), -0.1), color="accent", width=1.0)
    c.label((0.25, 1.42), "2i + 5j = 7", pos="right", size="footnotesize", color="accent")
    for p in PTS:
        c.point(p, r=2.2, color="accent" if p in IN else "ink", hollow=p not in IN)
        c.label(p, str(ORDER[p]), pos="above right" if p == (1, 1) else "above", size="footnotesize", gap=4)
        c.label(p, name(*p), pos="below left" if p in ((1, 1),) else "below", size="footnotesize", gap=4)
