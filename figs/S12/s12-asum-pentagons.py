"""S12, Chapter 2, fig:asum-pentagons. (a) Three regular pentagons with a common corner fill 3 x 108 = 324 degrees and
leave a gap of 36 degrees. (b) Two regular octagons and a square with a common corner fill 135 + 135 + 90 = 360.

Method: corner() walks round a regular polygon with n sides from the origin, starting in the direction t and
turning left by 360 / n at each corner, so the polygon fills the wedge from t to t + (n - 2) x 180 / n at the
origin. The code checks the wedges, the gap of 36 degrees and that the octagons and the square close up.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import LIGHT, PALE, angle_at, kid, mark, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

S = 1.0


def corner(n, t):
    pts = [np.zeros(2)]
    for k in range(n - 1):
        pts.append(polar(pts[-1], S, t + 360 * k / n))
    return pts


def inner(n):
    return (n - 2) * 180 / n


PENTS = [corner(5, t) for t in (0, 108, 216)]
for P in PENTS:
    assert abs(angle_at(P[0], P[1], P[-1]) - inner(5)) < 1e-9
assert abs(360 - 3 * inner(5) - 36) < 1e-9
MIX = [(8, 0), (8, 135), (4, 270)]
POLYS = [corner(n, t) for n, t in MIX]
assert abs(sum(inner(n) for n, _ in MIX) - 360) < 1e-9


@figure("s12-asum-pentagons", size=(WIDE, 2.2), panels=2, share=True, alt="Left: three regular pentagons with a common corner, and a gap of 36 degrees between the first and the third. Right: two regular octagons and a square with a common corner, which fill the space round it with no gap. Their angles 135, 135 and 90 degrees are marked.")
def asum_pentagons(a, b):
    kid(a)
    kid(b)
    for k, P in enumerate(PENTS):
        a.polygon(P, color="ink", width=1.0, fill=LIGHT if k % 2 else PALE)
    mark(a, (0, 0), 324, 360, label=r"36^\circ", r=22)
    for k, ((n, t), P) in enumerate(zip(MIX, POLYS)):
        b.polygon(P, color="ink", width=1.0, fill=LIGHT if n == 4 else PALE)
        mark(b, (0, 0), t, t + inner(n), label=rf"{round(inner(n))}^\circ", r=14, color="ink")
    a.point((0, 0))
    b.point((0, 0))
