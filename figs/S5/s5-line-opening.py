"""S5, Chapter 2, fig:line-road. The road from Kim's home to the school, drawn as a line from 0 (home) to 1 (school),
with 4 lamp posts at equal steps between them. Ben stands at the third post: three quarters of the way.

Method: the posts sit at k/4 of the road for k = 1, 2, 3; the program checks that the steps are equal and that Ben's
point is 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L = 8.0
POSTS = [F(k, 4) for k in range(1, 4)]
BEN = F(3, 4)
assert all(POSTS[i + 1] - POSTS[i] == F(1, 4) for i in range(len(POSTS) - 1)) and BEN in POSTS


@figure("s5-line-opening", size=(FULL, 2.0), alt="A straight road from a house on the left to a school on the right. Three lamp posts stand at equal steps along the road. A dot for Ben is at the third post.")
def opening(c):
    kid(c)
    c.path([(0, 0), (L, 0)], color="ink", width=1.2)
    # the house at 0 and the school at 1
    c.polygon([(-0.5, 0), (0, 0), (0, 0.6), (-0.25, 0.9), (-0.5, 0.6)], color="ink", width=0.8, fill="white")
    rect(c, L, 0, L + 0.9, 0.9, fill="white", width=0.8)
    c.polygon([(L, 0.9), (L + 0.45, 1.2), (L + 0.9, 0.9)], color="ink", width=0.8, fill="white")
    c.text((-0.25, -0.35), "home", pos="below")
    c.text((L + 0.45, -0.35), "school", pos="below")
    for p in POSTS:
        x = float(p) * L
        c.segment((x, 0), (x, 1.1), color="muted", width=1.2)
        c.circle((x, 1.15), 0.09, color="muted", width=0.8, fill="white")
    dot(c, float(BEN) * L, 0.0)
    c.text((float(BEN) * L, -0.35), "Ben", pos="below")
