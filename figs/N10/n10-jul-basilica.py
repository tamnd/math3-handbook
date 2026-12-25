"""N10, Chapter 13, fig:jul-basilica. The basilica, the filled Julia set of z^2 - 1.

K_c for c = -1, drawn as the inside of |f^40(z)| = 2 on a grid of 520 by 300 points over [-1.75, 1.75] x [-1.0, 1.0],
simplified to 0.6 of a cell (julkit). The dots are the superattracting cycle 0 -> -1 -> 0, and the hollow dots the
fixed points (1 -+ sqrt 5)/2, with multipliers of modulus 1.2361 and 3.2361 (checked), so both repel and lie in J_c.
The program checks that the orbit of 0.3 + 0.3i closes in on the cycle.
"""

import math

from julkit import modulus_field, orbit, outlines, plane

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

C = -1.0
X0, X1, Y0, Y1 = -1.75, 1.75, -1.0, 1.0
Z = plane(X0, X1, Y0, Y1, 520, 300)
SHAPES = outlines(modulus_field(C, Z, 40), 2.0, X0, X1, Y0, Y1)
ALPHA, BETA = (1 - math.sqrt(5)) / 2, (1 + math.sqrt(5)) / 2
assert abs(abs(2 * ALPHA) - 1.2361) < 1e-4 and abs(abs(2 * BETA) - 3.2361) < 1e-4
ORB = orbit(C, complex(0.3, 0.3), 30)
assert abs(ORB[-1]) < 0.05 and abs(ORB[-2] + 1) < 0.05

ALT = ("A dark shape along the real axis: a large round body about 0, a second round body about -1 to its left, an "
       "equal one on its right, and smaller round blobs attached at every pinch point, down to tiny ones near the "
       "ends at about -1.6 and 1.6.")


@figure("n10-jul-basilica", size=(FULL, 2.4), aspect="equal", alt=ALT)
def basilica(c):
    c.view(X0, X1, Y0, Y1)
    for s in SHAPES:
        c.path(s, color=None, closed=True, fill=tint("ink", 0.6))
    c.point((0, 0), "0", pos="below right", color="accent")
    c.point((-1, 0), "-1", pos="below", color="accent")
    c.point((ALPHA, 0), r"\alpha", pos="above", hollow=True)
    c.point((BETA, 0), r"\beta", pos="above", hollow=True)
