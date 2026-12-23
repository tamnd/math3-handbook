"""N13, Chapter 9, fig:hwt-opening. The pairs (p, a) for which M is bounded on L^p(|x|^a dx) on the line: -1 < a < p - 1.

The program checks the two marked points for p = 2 by the integrals of |x|^a and |x|^(-a/(p-1)) over (h, 1): both stay bounded for
h -> 0 exactly inside the set.
"""

import math

from mhb.figlib import FULL, figure


def integral(b, h):
    return -math.log(h) if b == -1 else (1 - h ** (b + 1)) / (b + 1)


def inside(p, a):
    return all(integral(b, 1e-40) < 1.02 * integral(b, 1e-20) for b in (a, -a / (p - 1)))


for p in (1.5, 2, 3, 4):
    for a in (-1.25, -1, -0.9, 0, 0.4, 0.5, 1, 1.5, 2, 2.5, 3, 3.5):
        assert inside(p, a) == (-1 < a < p - 1), (p, a)

ALT = ("A plane with p from 1 to 4.4 and a from -1.5 to 3.5. The gray set lies above the horizontal line a = -1 and below the "
       "rising line a = p - 1. Both lines are dashed and meet the line p = 1. A full point at p = 2, a = 1/2 lies inside, and a "
       "hollow point at p = 2, a = 1 lies on the rising line.")


@figure("n13-hwt-opening", size=(FULL * 0.72, 2.6), aspect="auto", alt=ALT)
def opening(c):
    P = 4.4
    c.region([(1, -1), (P, -1), (P, P - 1), (1, 0)], color="ink", k=0.86)
    c.axes(1, P, -1.5, 3.5, xlabel="p", ylabel="a", xticks=[2, 3, 4], yticks=[-1, 1, 2, 3], origin=(1, 0), zero="0", over=0.25)
    c.path([(1, -1), (P, -1)], color="accent", width=1.2, dash="dashed")
    c.path([(1, 0), (P, P - 1)], color="accent", width=1.2, dash="dashed")
    c.label((3, 2), "a = p - 1", pos="above left", size="scriptsize", gap=3)
    c.label((3, -1), "a = -1", pos="below", size="scriptsize", gap=3)
    c.point((2, 0.5))
    c.point((2, 1), hollow=True)
