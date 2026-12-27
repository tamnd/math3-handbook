"""N23, Chapter 9, fig:bsfn-first. J_0, J_1, Y_0 and Y_1 on (0, 15), from their series."""

import math

from mhb.figlib import FULL, figure

GAMMA = 0.5772156649015329
TOP = 15.0


def terms(x):
    t, h = 1.0, 0.0
    for m in range(70):
        yield m, t, h
        t *= -x * x / 4 / ((m + 1) * (m + 1))
        h += 1 / (m + 1)


def j0(x):
    return sum(t for _, t, _ in terms(x))


def j1(x):
    return sum(t * x / 2 / (m + 1) for m, t, _ in terms(x))


def y0(x):
    return 2 / math.pi * ((math.log(x / 2) + GAMMA) * j0(x) - sum(t * h for _, t, h in terms(x)))


def y1(x):
    s = sum(t * h * 2 * m / x for m, t, h in terms(x))
    return -2 / math.pi * (j0(x) / x - (math.log(x / 2) + GAMMA) * j1(x) - s)


for _x in (0.3, 1.0, 5.0, 10.0, 15.0):
    assert abs(j1(_x) * y0(_x) - j0(_x) * y1(_x) - 2 / (math.pi * _x)) < 1e-10
assert abs(y0(1) - 0.0882569642) < 1e-9 and abs(y1(1) + 0.7812128213) < 1e-9 and abs(j0(5) + 0.1775967713) < 1e-9

ALT = ("Two panels for x from 0 to 15. Left: a thick wave starts at the height 1 and a thin wave starts at 0 and has its first "
       "maximum 0.58 near 1.84. Both get slowly smaller. Right: a thick and a thin wave come up from below the picture at "
       "the left edge, the thick one first, and then oscillate like the curves on the left.")


@figure("n23-bsfn-first", size=(FULL, 2.4), aspect="auto", alt=ALT, panels=2, share=False)
def first(left, right):
    for c, lo in ((left, -0.6), (right, -1.2)):
        c.axes(0, TOP, lo, 1.1, xlabel="x", ylabel="", xticks=[5, 10, 15], yticks=[-0.5, 0.5, 1] if lo > -1 else [-1, -0.5, 0.5, 1],
               over=0.12, zero="", origin=(0, lo))
        c.segment((0, 0), (TOP, 0), color="muted", width=0.5)
    xs = [TOP * j / 300 for j in range(301)]
    left.curve([(x, j0(x)) for x in xs], color="series1", width=1.6)
    left.curve([(x, j1(x)) for x in xs], color="series2", width=0.9)
    left.label((1.2, j0(1.2)), "J_0", pos="above right", size="footnotesize", color="series1", gap=3)
    left.label((2.6, j1(2.6)), "J_1", pos="above right", size="footnotesize", color="series2", gap=3)
    fine = [0.02 + 0.98 * j / 200 for j in range(200)] + [1 + (TOP - 1) * j / 280 for j in range(281)]
    right.curve([(x, y0(x)) for x in fine if y0(x) >= -1.2], color="series1", width=1.6)
    right.curve([(x, y1(x)) for x in fine if y1(x) >= -1.2], color="series2", width=0.9)
    right.label((2.2, y0(2.2)), "Y_0", pos="above", size="footnotesize", color="series1", gap=4)
    right.label((4.4, y1(4.4)), "Y_1", pos="above right", size="footnotesize", color="series2", gap=3)
