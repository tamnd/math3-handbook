"""N6, Chapter 7, fig:fub-diagonal. The diagonal under counting measure and Lebesgue measure.

On [0, 1] x [0, 1] put counting measure mu on the first factor (the x axis) and Lebesgue measure m on the second
(the y axis). The diagonal D = {(x, x)} is closed. Left: its vertical section D_x at x = 0.35 is the point {0.35}
of the y axis, so m(D_x) = 0 for every x and the integral of x -> m(D_x) against mu is 0. Right: its horizontal
section D^y at y = 0.65 is the point {0.65} of the x axis, so mu(D^y) = 1 for every y and the integral of
y -> mu(D^y) against m is 1. Counting measure on [0, 1] is not sigma-finite, which is where the theorem fails.

The program checks that each vertical and each horizontal line meets the diagonal, sampled at 1000 points, in
exactly one point, on a grid of 1001 points per line.
"""

from mhb.figlib import FULL, figure

N = 1000
GRID = [i / N for i in range(N + 1)]
for t in GRID[::50]:
    assert sum(1 for y in GRID if (t, y) == (t, t)) == 1      # the vertical line through t
    assert sum(1 for x in GRID if (x, t) == (t, t)) == 1      # the horizontal line through t
XV, YH = 0.35, 0.65

ALT = ("Two panels, each the unit square with its diagonal drawn thick. Left: a dashed vertical line through x "
       "meets the diagonal in one point, which is marked on the y axis and labelled with Lebesgue measure 0. Right: "
       "a dashed horizontal line through y meets the diagonal in one point, marked on the x axis and labelled with "
       "counting measure 1.")


@figure("n6-fub-diagonal", size=(FULL * 0.85, 1.9), panels=2, alt=ALT)
def diagonal(a, b):
    for c in (a, b):
        c.axes(0, 1, 0, 1, xticks=(), yticks=(), over=0.12, zero="")
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.4)
        c.segment((0, 0), (1, 1), color="accent", width=1.4)
    a.helper((XV, 0), (XV, 1))
    a.point((XV, XV), r=1.8)
    a.helper((0, XV), (XV, XV))
    a.point((0, XV), color="accent", r=2.2)
    a.label((XV, 0), "x", pos="below", size="footnotesize")
    a.label((0, XV), "D_x", pos="left", size="footnotesize")
    a.label((0.68, 0.22), r"m(D_x) = 0", pos="center", size="footnotesize")
    a.caption = r"$\int m(D_x)\, d\mu = 0$"
    b.helper((0, YH), (1, YH))
    b.point((YH, YH), r=1.8)
    b.helper((YH, 0), (YH, YH))
    b.point((YH, 0), color="accent", r=2.2)
    b.label((0, YH), "y", pos="left", size="footnotesize")
    b.label((YH, 0), "D^y", pos="below", size="footnotesize")
    b.label((0.32, 0.85), r"\mu(D^y) = 1", pos="center", size="footnotesize")
    b.caption = r"$\int \mu(D^y)\, dm = 1$"
