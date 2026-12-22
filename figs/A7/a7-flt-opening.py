"""A7, Chapter 12, fig:flt-opening. A flat family and a map that is not flat.

Left: the curves xy = t for t = -1, 0, 1. Right: the (x, u)-plane with the map (x, u) -> (x, xu), its fibre x = 0
over the origin and its one-point fibre over (1, 1). The program checks both fibres and counts the points of the
curves over a finite field: every member has about q points, so every member is a curve.
"""

import numpy as np

from mhb.figlib import WIDE, figure

R = 2.2
BRANCH = np.exp(np.linspace(-np.log(R), np.log(R), 61))
for t0 in (-1.0, 1.0):
    assert np.allclose(BRANCH * (t0 / BRANCH), t0)

Q = 31
SIZES = {t0: sum((x * y - t0) % Q == 0 for x in range(Q) for y in range(Q)) for t0 in (-1, 0, 1)}
assert SIZES == {-1: Q - 1, 0: 2 * Q - 1, 1: Q - 1}   # one curve with a hole, two lines, one curve with a hole


def fibre(a, b):
    """The points (x, u) over F_Q with (x, xu) = (a, b)."""
    return [(x, u) for x in range(Q) for u in range(Q) if (x - a) % Q == 0 and (x * u - b) % Q == 0]


assert fibre(0, 0) == [(0, u) for u in range(Q)]
assert fibre(1, 1) == [(1, 1)]
assert fibre(0, 1) == []

ALT = ("Two panels. Left: the xy-plane with the two axes drawn thick as the member t = 0, the hyperbola of t = 1 in "
       "the first and third quadrants drawn thin, and the hyperbola of t = -1 in the other two quadrants dashed. "
       "Right: the (x, u)-plane with the vertical line x = 0 drawn thick and a single dot at (1, 1).")


@figure("a7-flt-opening", size=(WIDE * 0.85, 2.5), panels=2, alt=ALT)
def opening(left, right):
    left.segment((-R, 0), (R, 0), color="accent", width=2.0)
    left.segment((0, -R), (0, R), color="accent", width=2.0)
    for s in (1, -1):
        left.path([(s * x, s / x) for x in BRANCH], color="ink", width=0.8)
        left.path([(-s * x, s / x) for x in BRANCH], color="ink", width=0.8, dash="dashed")
    left.label((1.25, 1.25), "t = 1", pos="above right", size="footnotesize")
    left.label((-1.25, 1.25), "t = -1", pos="above left", size="footnotesize")
    left.label((R, 0), "t = 0", pos="right", size="footnotesize", color="accent")

    right.arrow((-R, 0), (R, 0), color="muted")
    right.arrow((0, -R), (0, R + 0.25), color="muted")
    right.label((R, 0), "x", pos="right", size="footnotesize")
    right.label((0, R + 0.25), "u", pos="above", size="footnotesize")
    right.segment((0, -R), (0, R - 0.15), color="accent", width=2.0)
    right.label((0, -1.5), r"\text{over } (0, 0)", pos="left", size="footnotesize", color="accent")
    right.point((1, 1), color="ink", r=2.2)
    right.label((1, 1), r"\text{over } (1, 1)", pos="above right", size="footnotesize")
