"""C4, Chapter 4, fig:ldual-pennies. The expected payment of matching pennies, with its saddle point.

The row player shows heads with probability s and the column player with probability r. The row player wins 1 when
the coins match and loses 1 otherwise, so the expected payment is F(s, r) = (2s - 1)(2r - 1). The level curve F = c
is the hyperbola r = 1/2 + c/(2(2s - 1)). The program checks this, and the saddle inequalities
F(s, 1/2) = 0 = F(1/2, r) on a grid."""

import numpy as np

from mhb.figlib import WIDE, figure


def F(s, r):
    return (2 * s - 1) * (2 * r - 1)


def level(c):
    return lambda s: 0.5 + c / (2 * (2 * s - 1))


G = np.linspace(0, 1, 101)
for s in G:
    assert F(s, 0.5) == 0 == F(0.5, s)
    if abs(s - 0.5) > 1e-6:
        for c in (-0.5, -0.25, 0.25, 0.5):
            assert abs(F(s, level(c)(s)) - c) < 1e-12
assert F(1, 1) == F(0, 0) == 1 and F(1, 0) == F(0, 1) == -1

ALT = ("The unit square with axes s and r. The lower left and upper right quarters are tinted. Four hyperbolas, two "
       "in each tinted quarter and two in each other quarter, curve around the centre. A cross of two lines in the "
       "accent colour, s = 1/2 and r = 1/2, divides the square, and the centre (1/2, 1/2) is marked as the saddle "
       "point. The tinted quarters are marked F > 0 and the other two F < 0.")


@figure("c4-ldual-pennies", size=(WIDE, 2.6), alt=ALT)
def pennies(c):
    c.view(-0.2, 1.25, -0.2, 1.2)
    c.region([(0, 0), (0.5, 0), (0.5, 0.5), (0, 0.5)], color="accent", k=0.85)
    c.region([(0.5, 0.5), (1, 0.5), (1, 1), (0.5, 1)], color="accent", k=0.85)
    c.axes(0, 1, 0, 1, xlabel="s", ylabel="r", xticks=[0.5, 1], yticks=[0.5, 1], xticklabels=["1/2", "1"],
           yticklabels=["1/2", "1"])
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.4)
    for cv in (-0.5, -0.25, 0.25, 0.5):
        lo = 0.5 + abs(cv) / 2       # 2s - 1 >= 2|c| keeps r in [0, 1]
        c.function(level(cv), lo, 1, n=200, color="ink", width=0.6)
        c.function(level(cv), 0, 1 - lo, n=200, color="ink", width=0.6)
    c.segment((0.5, 0), (0.5, 1), color="accent", width=1.0)
    c.segment((0, 0.5), (1, 0.5), color="accent", width=1.0)
    c.point((0.5, 0.5), color="accent")
    c.label((0.67, 0.67), "F > 0", size="scriptsize", pos="center")
    c.label((0.33, 0.33), "F > 0", size="scriptsize", pos="center")
    c.label((0.67, 0.33), "F < 0", size="scriptsize", pos="center")
    c.label((0.33, 0.67), "F < 0", size="scriptsize", pos="center")
