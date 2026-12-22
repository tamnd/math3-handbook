"""N9, Chapter 10, fig:pcs-n-wave. Burgers' equation with -1 on (-1, 0) and 2 on (0, 1), at the times 0, 2 and 8.

The program computes u = (x - y)/t with the minimum point y of (x - y)^2/(2t) + G(y) on a grid, and asserts that it is
x/t for -sqrt(2t) < x < 2 sqrt(t) and 0 outside. The areas of the two triangles are 1 and 2.
"""

from math import sqrt

from mhb.figlib import FULL, figure


def big_g(y):
    return 0 if y <= -1 else -(y + 1) if y <= 0 else -1 + 2 * y if y <= 1 else 1


def ends(t):
    return -sqrt(2 * t), 2 * sqrt(t)


for t in (2, 8):
    a, b = ends(t)
    assert abs(a * a / (2 * t) - 1) < 1e-12 and abs(b * b / (2 * t) - 2) < 1e-12
    for x in (a - 0.3, a + 0.2, a / 2, 0.1, b / 3, b - 0.2, b + 0.3):
        y = min((k / 500 for k in range(-4000, 4001)), key=lambda y: (x - y) ** 2 / (2 * t) + big_g(y))
        assert abs((x - y) / t - (x / t if a < x < b else 0)) < 2e-3

ALT = ("Three panels with the graph of u. At time 0 it is -1 on (-1, 0) and 2 on (0, 1). At time 2 it is a straight line "
       "through the origin between x = -2 and x = 2.83, with jumps to 0 at both ends. At time 8 the line goes from "
       "x = -4 to x = 5.66 and is lower.")


@figure("n9-pcs-n-wave", size=(FULL * 0.9, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def draw(*panels):
    for c, t in zip(panels, (0, 2, 8)):
        c.axes(-5, 6.4, -1.25, 2.2, xlabel="x", ylabel="u", xticks=[-4, 4], xticklabels=["" if t == 8 else "-4", "4"],
               yticks=[1, 2], over=0.25, zero="")
        if t == 0:
            pieces = [[(-5, 0), (-1, 0)], [(-1, -1), (0, -1)], [(0, 2), (1, 2)], [(1, 0), (6.2, 0)]]
        else:
            a, b = ends(t)
            pieces = [[(-5, 0), (a, 0)], [(a, a / t), (b, b / t)], [(b, 0), (6.2, 0)]]
        for p, q in zip(pieces, pieces[1:]):
            c.segment(p[1], q[0], color="series1", width=0.5, dash="dashed")
        for p in pieces:
            c.path(p, color="series1", width=1.5)
        if t == 8:
            c.label((-4, 0), "-4", pos="above", size="footnotesize", gap=3)
        c.caption = f"$t = {t}$"
