"""S7, Chapter 2, fig:prot-opposite. Two straight lines cross at a point and make four angles a, b, c and d. The
angles a and c face each other, and so do b and d: these are the opposite angles. Here a and c are 40 degrees and
b and d are 140 degrees.

Method: one line is at the directions 0 and 180, the other at 40 and 220; asserts check that a + b = 180,
b + c = 180 and a = c, the steps of the proof in the text.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, kid, polar  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

V, L = (0.0, 0.0), 1.9
DIRS = [0, 40, 180, 220]
A, B, C, D = [(DIRS[(k + 1) % 4] - DIRS[k]) % 360 for k in range(4)]
assert A + B == 180 and B + C == 180 and A == C == 40 and B == D == 140


@figure("s7-prot-opposite", size=(HALF, 1.6), alt="Two lines cross and make four angles a, b, c and d; a faces c and b faces d.")
def prot_opposite(c):
    kid(c)
    for d in DIRS:
        arm(c, V, d, L)
    c.point(V, r=1.5)
    for k, (name, col) in enumerate((("a", "accent"), ("b", "ink"), ("c", "accent"), ("d", "ink"))):
        c.angle(V, polar(V, 1, DIRS[k]), polar(V, 1, DIRS[(k + 1) % 4]), label=name, r=14 if col == "accent" else 10,
                color=col)
