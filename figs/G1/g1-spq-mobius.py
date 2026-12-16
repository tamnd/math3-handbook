"""G1, Chapter 3, fig:spq-mobius. The Moebius band in space.

The map M(u, v) = ((R + w v cos(u/2)) cos u, (R + w v cos(u/2)) sin u, w v sin(u/2)) on [0, 2 pi] x [-1, 1] glues the
edge u = 0 to the edge u = 2 pi with a flip, since M(2 pi, v) = M(0, -v); this is the square of fig:spq-gluing-words
(d). The program checks the flip and that M is injective on [0, 2 pi) x [-1, 1] on a grid. The boundary v = +1 or -1
is one circle: going once round from v = 1 ends at v = -1, so it closes only after two turns. It is drawn thick; the
core circle v = 0 is drawn in the accent.
"""

import math

import numpy as np
from spqkit import mobius, surface

from mhb.figlib import FULL, figure

R, W = 1.0, 0.42
M = mobius(R, W)
for v in np.linspace(-1, 1, 9):
    assert np.allclose(M(2 * math.pi, v), M(0, -v))
pts = [M(u, v) for u in np.linspace(0, 2 * math.pi, 48, endpoint=False) for v in np.linspace(-1, 1, 9)]
assert min(np.linalg.norm(p - q) for i, p in enumerate(pts) for q in pts[i + 1:]) > 1e-3
ALT = ("A shaded Moebius band seen from above at an angle: a strip that turns once as it goes round. Its edge is one "
       "thick curve that goes round twice before it closes, and a thin circle runs along the middle of the strip.")


@figure("g1-spq-mobius", size=(FULL, 2.1), view=(-70, 32), alt=ALT)
def mobius_band(c):
    us = np.linspace(0, 4 * math.pi, 481)
    edge = [M(u, 1.0) for u in us]                 # v = 1 for u in [0, 2 pi] continues as v = -1 after the turn
    core = [M(u, 0.0) for u in np.linspace(0, 2 * math.pi, 241)]
    surface(c, M, 0, 2 * math.pi, -1, 1, 72, 8, lo=0.3, hi=0.88, bias=0.02,
            curves=[(edge, {"color": "ink", "width": 1.4}), (core, {"color": "accent", "width": 1.0})])
