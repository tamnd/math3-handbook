"""S7, Chapter 5, fig:perim-string. The perimeter of a curved shape. (a) A string laid along the edge of a leaf,
from the tip all the way around and back to the tip. (b) The same string pulled straight over a ruler: it reaches
the 17 cm mark, so the perimeter of the leaf is about 17 cm.

Method: the leaf is a lens made of two arcs of a circle with radius R that meet at the tip and at the stem, each
arc of 2 x THETA. R is chosen so that the two arcs together are 17 cm long, and an assert checks the length of
the drawn outline (a polyline of many short pieces) against the 17 cm on the ruler.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, SHADE, dist, kid, ruler  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LENGTH = 17.0                      # cm, the perimeter of the leaf
THETA = math.radians(50)
R = LENGTH / (4 * THETA)           # two arcs, each 2 x THETA of a circle of radius R
HALF = R * math.sin(THETA)         # half the distance from the stem to the tip
SAG = R * (1 - math.cos(THETA))    # half the width of the leaf


def leaf(n=90):
    top = [(R * math.sin(t), -R * math.cos(THETA) + R * math.cos(t))
           for t in (THETA - 2 * THETA * k / n for k in range(n + 1))]
    bottom = [(x, -y) for x, y in reversed(top)][1:-1]
    return top + bottom


LEAF = leaf()
drawn = sum(dist(p, q) for p, q in zip(LEAF, LEAF[1:] + LEAF[:1]))
assert abs(drawn - LENGTH) < 0.01 and 3 < 2 * SAG < 4


@figure("s7-perim-string", size=(FULL, 2.5), panels=2, cols=1, share=False, alt="A string along the edge of a leaf, and the same string pulled straight over a ruler, where it reaches the 17 centimetre mark.")
def string_fig(a, b):
    kid(a, "normalsize")
    kid(b, "normalsize")
    a.polygon(LEAF, fill=LIGHT, width=1.0)
    a.segment((-HALF, 0), (HALF, 0), color="accent", width=0.5)
    for k in (-2, -1, 0, 1, 2):
        x = k * HALF / 3
        a.segment((x, 0), (x + 0.6, 0.9 * SAG * math.cos(x / HALF * math.pi / 2)), color="accent", width=0.4)
    a.segment((-HALF - 1.0, -0.2), (-HALF, 0), color="ink", width=1.0)
    outer = [(x * 1.06, y * 1.18) for x, y in LEAF]
    a.path(outer, color="ink", width=1.6, dash="dashed", closed=True)
    a.point((HALF * 1.06, 0), r=2.6, color="accent")
    a.text((HALF * 1.06 + 0.25, 0), "start and end", pos="right")
    a.caption = "the string goes all around"
    X = ruler(b, 0, 180, u=0.6, at=(0.0, 0.0), h=0.8, size="normalsize")
    b.segment((X(0), 0.3), (X(170), 0.3), color="ink", width=1.6, dash="dashed")
    b.point((X(0), 0.3), r=2.2, color="accent")
    b.point((X(170), 0.3), r=2.2, color="accent")
    b.segment((X(170), 0.3), (X(170), 0), color="muted", width=0.5, dash="dotted")
    b.caption = "the same string, pulled straight: 17 cm"
