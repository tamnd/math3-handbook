"""N23, Chapter 9, fig:bsfn-hankel. J_0 with the first one and the first two terms of Hankel's expansion."""

import math

from mhb.figlib import FULL, figure


def j0(x):
    t, s = 1.0, 0.0
    for m in range(60):
        s += t
        t *= -x * x / 4 / ((m + 1) * (m + 1))
    return s


def one(x):
    return math.sqrt(2 / (math.pi * x)) * math.cos(x - math.pi / 4)


def two(x):
    return one(x) + math.sqrt(2 / (math.pi * x)) * math.sin(x - math.pi / 4) / (8 * x)


assert abs(j0(5) + 0.1775967713) < 1e-10 and abs(one(5) + 0.1703775738) < 1e-10
assert all(abs(two(3 + 0.05 * j) - j0(3 + 0.05 * j)) < 0.003 for j in range(141))

ALT = ("Three curves for x from 0 to 7. The solid one starts at the height 1, crosses the axis near 2.4 and 5.5 and gets "
       "smaller. The dashed one comes from above the picture at the left edge, crosses the solid one and lies a little below it "
       "up to about 3. The dotted one comes from below the picture at the left edge and lies on the solid one from about 3 on.")


@figure("n23-bsfn-hankel", size=(FULL * 0.85, 2.8), aspect="auto", alt=ALT)
def hankel(c):
    c.axes(0, 7, -0.5, 1.15, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[-0.5, 0.5, 1], over=0.12, zero="", origin=(0, -0.5))
    c.segment((0, 0), (7, 0), color="muted", width=0.5)
    c.curve([(7 * j / 300, j0(7 * j / 300)) for j in range(301)], color="series1", width=1.5)
    fine = [0.01 + 0.01 * j for j in range(700)]
    c.path([(x, one(x)) for x in fine if one(x) < 1.15], color="series2", width=1.0, dash="dashed")
    c.path([(x, two(x)) for x in fine if two(x) > -0.5], color="ink", width=1.0, dash="dotted")
    c.label((1.7, j0(1.7)), "J_0", pos="above right", size="footnotesize", color="series1", gap=3)
