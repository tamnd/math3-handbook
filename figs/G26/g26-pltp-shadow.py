"""G26, Chapter 3, fig:pltp-shadow. The cube [-1, 1]^3 seen along its diagonal, and its image under pi.

Left: the orthogonal projection of the cube onto the plane x1 + x2 + x3 = 0, in an orthonormal basis of that plane.
The program checks that the six outer corners lie on a circle and are 60 degrees apart, so the outline is a regular
hexagon, and that the corners +-(1, 1, 1) go to the center. Right: the image under pi(x) = (x1 - x3, x2 - x3). The
program checks that it has the six corners of Section 3.1 and that each of them satisfies two of the inequalities
|y1| <= 2, |y2| <= 2, |y1 - y2| <= 2 with equality.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

CORNERS = np.array(list(itertools.product((-1, 1), repeat=3)), dtype=float)
EDGES = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(CORNERS[i] != CORNERS[j]) == 1]
assert len(EDGES) == 12

U1 = np.array([1.0, -1.0, 0.0]) / math.sqrt(2)
U2 = np.array([1.0, 1.0, -2.0]) / math.sqrt(6)
SHADOW = np.array([[c @ U1, -(c @ U2)] for c in CORNERS])
ONE = np.ones(3)
for c, s in zip(CORNERS, SHADOW):
    if abs(abs(c @ ONE) - 3) < 1e-12:
        assert np.allclose(s, 0)
    else:
        assert np.isclose(np.linalg.norm(s), 2 * math.sqrt(2 / 3))
OUTER = sorted((s for c, s in zip(CORNERS, SHADOW) if abs(abs(c @ ONE) - 3) > 1e-12),
               key=lambda s: math.atan2(s[1], s[0]))
ANG = [math.degrees(math.atan2(s[1], s[0])) % 360 for s in OUTER]
GAPS = [(ANG[(i + 1) % 6] - ANG[i]) % 360 for i in range(6)]
assert np.allclose(GAPS, 60)

PI = np.array([[c[0] - c[2], c[1] - c[2]] for c in CORNERS])
HEX = [(2, 2), (2, 0), (0, -2), (-2, -2), (-2, 0), (0, 2)]
assert {tuple(int(v) for v in p) for p in PI} == set(HEX) | {(0, 0)}
for y in HEX:
    vals = [abs(y[0]), abs(y[1]), abs(y[0] - y[1])]
    assert max(vals) <= 2 and sum(v == 2 for v in vals) == 2

FRONT = CORNERS @ ONE  # the viewer looks from the side of +(1, 1, 1)

ALT = ("Two panels. Left: a cube drawn as seen along its long diagonal; its outline is a shaded regular hexagon, and "
       "three edges meet at the center in front while three dashed edges meet there behind. Right: a shaded hexagon in "
       "the plane with the corners (2, 2), (2, 0), (0, -2), (-2, -2), (-2, 0) and (0, 2).")


@figure("g26-pltp-shadow", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def shadow(left, right):
    left.region(OUTER, color="accent", edge="accent")
    for i, j in EDGES:
        back = FRONT[i] + FRONT[j] < -0.5
        left.segment(SHADOW[i], SHADOW[j], color="ink", width=0.6, dash="dashed" if back else "solid")
    left.point((0, 0), r=1.0)
    right.region(HEX, color="accent", edge="accent")
    for p in HEX:
        right.point(p, r=1.0)
    right.label((2, 2), "(2,2)", pos="right")
    right.label((2, 0), "(2,0)", pos="right")
    right.label((0, -2), "(0,-2)", pos="right")
    right.label((-2, -2), "(-2,-2)", pos="left")
    right.label((-2, 0), "(-2,0)", pos="left")
    right.label((0, 2), "(0,2)", pos="left")
    right.label((0, -2.3), "\\pi(C)", pos="below")
