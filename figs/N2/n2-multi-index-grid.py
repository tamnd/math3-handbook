"""N2, Chapter 6, fig:hder-multi-index-grid.

The multi-indices alpha = (alpha_1, alpha_2) with |alpha| <= 3 as points of a grid, each with its monomial
x^alpha_1 y^alpha_2, and the lines alpha_1 + alpha_2 = m that join the points of order m.

The method: the program lists the multi-indices and checks that there are m + 1 of order m, that is
binom(m + n - 1, n - 1) with n = 2, and 10 in all.
"""

import math

from mhb.figlib import figure

POINTS = [(i, j) for i in range(4) for j in range(4) if i + j <= 3]
for m in range(4):
    assert sum(1 for i, j in POINTS if i + j == m) == math.comb(m + 1, 1) == m + 1
assert len(POINTS) == 10


def monomial(i, j):
    def part(v, e):
        return "" if e == 0 else v if e == 1 else f"{v}^{e}"
    s = part("x", i) + part("y", j)
    return s or "1"


ALT = ("A quarter plane grid with axes alpha 1 to the right and alpha 2 upwards. Ten dots sit at the points with "
       "whole coordinates whose sum is at most 3, each labelled with its monomial: 1 at the origin, x and y next, "
       "then x^2, xy, y^2, and x^3, x^2 y, x y^2, y^3. Four parallel diagonal lines join the dots of the same order "
       "0, 1, 2 and 3.")


@figure("n2-multi-index-grid", size=(2.8, 2.6), alt=ALT)
def multi_index_grid(c):
    c.view(-0.5, 4.0, -0.5, 3.9)
    c.axes(0, 3.4, 0, 3.4, xlabel=r"\alpha_1", ylabel=r"\alpha_2", xticks=(1, 2, 3), yticks=(1, 2, 3))
    for m in range(1, 4):
        c.segment((m, 0), (0, m), color="light", width=0.6)
    for i, j in POINTS:
        c.point((i, j), color="accent")
        c.label((i, j), monomial(i, j), pos="above right", size="footnotesize")
