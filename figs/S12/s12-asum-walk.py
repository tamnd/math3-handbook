"""S12, Chapter 2, fig:asum-walk. (a) A walk counterclockwise round a convex pentagon. At each corner the side is
extended (dashed) and the walker turns left through the exterior angle e1 to e5. (b) The five exterior angles,
moved to one point side by side, fill one full turn.

Method: the pentagon has its vertices near a circle at the directions of SHAPE. The exterior angle at a vertex is
the turn from the direction of the side that comes in to the direction of the side that goes out. The code checks
that each turn is to the left and that the five turns add up to 360 degrees.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import LIGHT, PALE, between, direction, kid, mark, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

SHAPE = [(1.0, 250), (1.1, 330), (0.95, 30), (1.05, 110), (1.0, 175)]
P = [polar((0.0, 0.0), r, t) for r, t in SHAPE]
N = len(P)
DIN = [direction(P[i - 1], P[i]) for i in range(N)]
DOUT = [direction(P[i], P[(i + 1) % N]) for i in range(N)]
TURN = [between(DIN[i], DOUT[i]) for i in range(N)]
assert all(0 < t < 180 for t in TURN) and abs(sum(TURN) - 360) < 1e-9


@figure("s12-asum-walk", size=(WIDE, 2.2), panels=2, share=False, alt="Left: a pentagon with arrows along its sides, going counterclockwise. At each corner the side is extended with a dashed line, and the turn to the next side is marked e1 to e5. Right: five wedges with the angles e1 to e5, put side by side round one point, fill a full circle.")
def asum_walk(a, b):
    kid(a)
    kid(b)
    a.polygon(P, color="ink", width=1.3, fill=PALE)
    for i in range(N):
        q = P[(i + 1) % N]
        a.arrow(P[i] + 0.35 * (q - P[i]), P[i] + 0.6 * (q - P[i]), color="ink", width=1.0)
        end = polar(P[i], 0.5, DIN[i])
        a.segment(P[i], end, color="muted", width=0.9, dash="dashed")
        mark(a, P[i], DIN[i], DOUT[i], label=f"e_{i + 1}", r=14)
    start = 90.0
    for i in range(N):
        wedge = [np.zeros(2)] + [polar((0, 0), 1.0, t) for t in np.linspace(start, start + TURN[i], 30)]
        b.path(wedge, color="ink", width=0.9, closed=True, fill=LIGHT if i % 2 else PALE)
        b.label(polar((0, 0), 0.62, start + TURN[i] / 2), f"e_{i + 1}", pos="center")
        start += TURN[i]
    b.point((0, 0))
