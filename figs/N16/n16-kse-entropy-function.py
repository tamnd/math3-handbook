"""N16, Chapter 8, fig:kse-entropy-function. The entropy H(p, 1 - p) in bits, and its tangent at p = 0.2.

The slope of the tangent is log2((1 - p)/p) = 2. The program asserts this slope, the value 0.4690 at p = 0.1, and that
the curve lies below the tangent.
"""

import math

from mhb.figlib import FULL, figure


def h(p):
    return -sum(t * math.log2(t) for t in (p, 1 - p) if t > 0)


P0 = 0.2
SLOPE = (h(P0 + 1e-6) - h(P0 - 1e-6)) / 2e-6


def tangent(p):
    return h(P0) + 2 * (p - P0)


assert abs(SLOPE - 2) < 1e-6 and abs(h(0.1) - 0.4690) < 5e-5 and h(0.5) == 1
assert all(h(k / 200) <= tangent(k / 200) + 1e-12 for k in range(201))

ALT = ("The curve of H(p, 1 - p) for p from 0 to 1. It is 0 at both ends and has its largest value 1 at one half. A "
       "straight line touches it at p = 0.2 and stays above it.")


@figure("n16-kse-entropy-function", size=(FULL * 0.7, 2.4), aspect="auto", alt=ALT)
def entropy(c):
    c.axes(0, 1.06, 0, 1.22, xlabel="p", ylabel="", xticks=[0.1, 0.2, 0.5, 1], yticks=[0.469, 1],
           yticklabels=["0.469", "1"], over=0.0)
    c.segment((0, 1), (0.5, 1), color="light", width=0.6)
    c.segment((0.5, 0), (0.5, 1), color="light", width=0.6)
    c.segment((0, h(0.1)), (0.1, h(0.1)), color="light", width=0.6)
    c.segment((0.1, 0), (0.1, h(0.1)), color="light", width=0.6)
    pts = [((1 - math.cos(math.pi * k / 160)) / 2, h((1 - math.cos(math.pi * k / 160)) / 2)) for k in range(161)]
    c.polyline(pts, color="accent", width=1.4)
    c.segment((0, tangent(0)), (0.42, tangent(0.42)), color="ink", width=0.8, dash="dashed")
    c.point((0.1, h(0.1)), color="accent")
    c.point((P0, h(P0)), color="ink")
    c.label((0.8, h(0.8)), "H(p, 1 - p)", pos="above right", size="footnotesize", color="accent")
