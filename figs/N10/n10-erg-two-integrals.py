"""N10, Chapter 11, fig:erg-two-integrals. A map with two invariant integrals.

The map S(x) = 3x^2 - 2x^3 of [0, 1] fixes 0, 1/2 and 1; S'(0) = S'(1) = 0 and S'(1/2) = 3/2, so 0 and 1 attract
and 1/2 repels. The left panel draws the graph and the cobwebs from 0.45 and 0.55. The right panel draws the
Birkhoff averages of g(x) = x along the two orbits for n = 1, ..., 100. The program checks the fixed points and
derivatives, that S(1 - x) = 1 - S(x), and the averages 0.2128 and 0.0213 at n = 10 and 100 from 0.45, which the
Go package examples/N10/ergodic also gives; by the symmetry the averages from 0.55 are 1 minus these.
"""

from mhb.figlib import FULL, figure, style

from ergkit import averages
from n10tick import halo_ticks


def S(x):
    return x * x * (3 - 2 * x)


assert S(0) == 0 and S(0.5) == 0.5 and S(1) == 1
assert all(abs(S(1 - k / 100) - (1 - S(k / 100))) < 1e-15 for k in range(101))
assert abs(6 * 0.5 * (1 - 0.5) - 1.5) < 1e-15        # S'(x) = 6x(1 - x)
N = 100


def orbit(x, n):
    out = []
    for _ in range(n):
        out.append(x)
        x = S(x)
    return out


NS = list(range(1, N + 1))
LO, HI = averages(orbit(0.45, N), NS), averages(orbit(0.55, N), NS)
assert abs(LO[9] - 0.2128) < 5e-5 and abs(LO[99] - 0.0213) < 5e-5
assert all(abs(a + b - 1) < 1e-12 for a, b in zip(LO, HI))

ALT = ("Two panels. Left: the S-shaped graph of the map on the unit square with the dashed diagonal, crossing it at "
       "0, 1/2 and 1, and two staircases from 0.45 and 0.55 that run towards the corners 0 and 1 and stop near 0.08 "
       "and 0.92. Right: two curves of averages against n from 1 to 100, one falling from 0.45 towards 0, the other "
       "rising from 0.55 towards 1.")


@figure("n10-erg-two-integrals", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def two(a, b):
    a.view(-0.12, 1.12, -0.1, 1.12)
    a.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06)
    a.path([(0, 0), (1, 1)], color="muted", dash="dashed", width=style.CTRL)
    a.curve([(k / 200, S(k / 200)) for k in range(201)], color="ink", width=style.CURVE)
    for x0, col in ((0.45, "accent"), (0.55, "accent")):
        x, pts = x0, [(x0, 0)]
        for _ in range(6):
            y = S(x)
            pts += [(x, y), (y, y)]
            x = y
        a.path(pts, color=col, width=style.CTRL)
    a.point((0.5, 0.5), r=1.7, hollow=True)
    a.point((0, 0), r=1.7)
    a.point((1, 1), r=1.7)
    a.caption = "the map $S$"
    sx = 0.01
    b.view(-0.15, sx * N + 0.12, -0.1, 1.12)
    b.axes(0, sx * N, 0, 1, xlabel="n", ylabel="", xticks=[0.5, 1], xticklabels=["50", "100"],
           yticks=[0.5, 1], over=0.06)
    b.curve([(sx * n, v) for n, v in zip(NS, LO)], color="accent", width=style.CURVE)
    b.curve([(sx * n, v) for n, v in zip(NS, HI)], color="ink", width=style.CURVE)
    b.caption = "the averages of $x$"
    halo_ticks(a, b)
