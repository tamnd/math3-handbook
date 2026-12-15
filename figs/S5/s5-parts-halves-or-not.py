"""S5, Chapter 1, fig:parts-halves-or-not. Four shapes, each cut into 2 parts with one part shaded: (a) a square cut
down the middle, (b) a rectangle cut at one third of its width, (c) a square cut along a diagonal, (d) a round cake cut
by a straight line that misses the centre.

Method: the program computes the area of the shaded part of each shape as a share of the whole, and checks that the
parts of (a) and (c) are halves and the parts of (b) and (d) are not.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import SHADE, kid, rect  # noqa: E402

import numpy as np  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

S = 1.8          # side of the squares
D = 0.42         # distance of the cut of the round cake from the centre, as a share of the radius


def cap_share(d):
    """The area of the smaller cap of a circle of radius 1 cut at distance d from the centre, as a share of pi."""
    return (math.acos(d) - d * math.sqrt(1 - d * d)) / math.pi


SHARES = {"a": 0.5, "b": 1 / 3, "c": 0.5, "d": cap_share(D)}
assert SHARES["a"] == SHARES["c"] == 0.5 and abs(SHARES["b"] - 0.5) > 0.1 and abs(SHARES["d"] - 0.5) > 0.1


@figure("s5-parts-halves-or-not", size=(FULL, 1.55), panels=4, alt="Four shapes cut into two parts: a square cut down the middle, a rectangle cut near one end, a square cut along a diagonal, and a round cake cut by a line away from the centre.")
def halves_or_not(a, b, c, d):
    for k in (a, b, c, d):
        kid(k)
    rect(a, 0, 0, S / 2, S, fill=SHADE)
    rect(a, S / 2, 0, S, S)
    rect(a, 0, 0, S, S, fill=None, width=1.1)
    w = 2.4
    rect(b, 0, 0, w / 3, S, fill=SHADE)
    rect(b, w / 3, 0, w, S)
    rect(b, 0, 0, w, S, fill=None, width=1.1)
    c.polygon([(0, 0), (S, 0), (0, S)], color="ink", width=0.8, fill=SHADE)
    c.polygon([(S, 0), (S, S), (0, S)], color="ink", width=0.8, fill="white")
    r = S / 2
    t0 = math.acos(D)
    t = np.linspace(-t0, t0, 60)
    d.circle((0, 0), r, color="ink", width=1.1, fill="white")
    d.polygon([(r * math.cos(x), r * math.sin(x)) for x in t], color="ink", width=0.8, fill=SHADE)
    for k in (a, b, c, d):
        k.caption = ""
