"""A10, Chapter 4, fig:drvf-long. The long exact sequence of derived functors as a staircase.

One row for each degree 0, 1, 2. The connecting morphism goes from the right end of a row to the left end of the next.
"""

from mhb.figlib import FULL, figure

ALT = ("Three rows. The first row is 0, F of A, F of B, F of C with arrows between them. The second and the third row "
       "have the first and the second derived functor at A, B and C. Colored arrows with the name delta lead from the "
       "right end of a row, around and down, to the left end of the next row. Dots follow after the third row.")

X = [0.0, 1.8, 3.6]
NAMES = ["F({})", "R^1F({})", "R^2F({})"]
DY = 1.05


@figure("a10-drvf-long", size=(FULL, 2.6), alt=ALT)
def long(c):
    c.label((-1.6, 2 * DY), "0", pos="center")
    c.arrow((-1.4, 2 * DY), (-0.5, 2 * DY), color="ink", width=0.6)
    for r, name in enumerate(NAMES):
        y = (2 - r) * DY
        for x, obj in zip(X, "ABC"):
            c.label((x, y), name.format(obj), pos="center")
        for k in (0, 1):
            c.arrow((X[k] + 0.55, y), (X[k + 1] - 0.55, y), color="ink", width=0.6)
        m = y - DY / 2
        if r < 2:
            c.path([(X[2] + 0.55, y), (4.75, y), (4.9, y - 0.15), (4.9, m + 0.15), (4.75, m), (-1.15, m),
                    (-1.3, m - 0.15), (-1.3, m - DY / 2 + 0.15), (-1.15, m - DY / 2), (-0.55, m - DY / 2)],
                   color="accent", width=0.8, arrow="->")
            c.label((1.8, m), r"\delta", pos="below", color="accent")
        else:
            c.arrow((X[2] + 0.55, y), (4.7, y), color="accent", width=0.8)
            c.label((4.95, y), r"\cdots", pos="center")
