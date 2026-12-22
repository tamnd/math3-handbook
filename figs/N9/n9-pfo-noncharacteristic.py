"""N9, Chapter 2, fig:pfo-noncharacteristic. Data on a good curve and on a characteristic one.

The characteristic lines of u_x + (1/2) u_y = 0 have the slope 1/2. The curve of (a) is x = 0.35 sin(1.6 y); the
determinant of its tangent (x', 1) and the direction (1, 1/2) is x'/2 - 1, which stays below -0.7. So y - x/2 increases
along the curve, and it meets each line once.
"""

import math

from mhb.figlib import FULL, figure


def gamma(y):
    return (0.35 * math.sin(1.6 * y), y)


YS = [-1.9 + 3.8 * i / 200 for i in range(201)]
assert max(0.35 * 1.6 * math.cos(1.6 * y) / 2 - 1 for y in YS) < -0.7
LEVELS = [y - x / 2 for x, y in map(gamma, YS)]
assert all(q > p for p, q in zip(LEVELS, LEVELS[1:]))


def clip(c0):
    """The part of the line y = c0 + x/2 in the box |x| <= 3, |y| <= 2."""
    x0, x1 = max(-3.0, 2 * (-2 - c0)), min(3.0, 2 * (2 - c0))
    return ((x0, c0 + x0 / 2), (x1, c0 + x1 / 2)) if x1 - x0 > 0.2 else None


ALT = ("Two panels with the same family of thin parallel lines of slope 1/2. (a) A thick curve runs from bottom to top "
       "and crosses seven of the lines, each once; the crossing points are marked. (b) The thick curve is one of the lines.")


@figure("n9-pfo-noncharacteristic", size=(FULL * 0.95, 1.9), panels=2, alt=ALT)
def data(left, right):
    for c in (left, right):
        c.view(-3.1, 3.1, -2.1, 2.1)
        for i in range(-6, 7):
            s = clip(i / 2)
            if s:
                c.segment(*s, color="muted", width=0.5)
    left.curve([gamma(y) for y in YS], color="accent", width=1.6)
    for i in range(-3, 4):
        lo, hi = -1.9, 1.9
        for _ in range(60):
            mid = (lo + hi) / 2
            x, y = gamma(mid)
            lo, hi = (mid, hi) if y - x / 2 < i / 2 else (lo, mid)
        left.point(gamma(lo), color="ink", r=1.4)
    left.label(gamma(1.9), r"\gamma", pos="above", color="accent", gap=3)
    right.segment((-3, -1.5), (3, 1.5), color="accent", width=1.6)
    right.label((3, 1.5), r"\gamma", pos="right", color="accent", gap=3)
