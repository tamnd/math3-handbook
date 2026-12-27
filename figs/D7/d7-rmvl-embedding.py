"""D7, Chapter 5, fig:rmvl-embedding. A scheme of the sets of candidates while a 4-cycle is placed. The scheme is not
computed from a graph. The program checks that each chosen vertex lies in its set of candidates.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from rmvlkit import R, band, cut  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

C = {1: (0.0, 1.7), 2: (1.7, 1.7), 3: (1.7, 0.0), 4: (0.0, 0.0)}
RAD = 0.52
H2, H3, H4, H41 = (200, 0.05), (110, 0.0), (75, 0.0), (0, 0.05)   # half planes that cut the candidates
X = {1: (0.1, 1.62), 2: (1.45, 1.55), 3: (1.6, 0.25)}
STEPS = [
    ({2: [H2], 3: [], 4: [H4]}, 1),
    ({3: [H3], 4: [H4]}, 2),
    ({4: [H4, H41]}, 3),
]


def inside(p, i, halves):
    x, y = p[0] - C[i][0], p[1] - C[i][1]
    return math.hypot(x, y) < RAD and all(
        x * math.cos(math.radians(a)) + y * math.sin(math.radians(a)) >= s * RAD for a, s in halves)


assert inside(X[1], 1, []) and inside(X[2], 2, [H2]) and inside(X[3], 3, [H3])

ALT = ("Three panels with four circles V1 to V4 at the corners of a square, joined by light bands along the sides. "
       "In the first panel a dot x1 is in V1, half of V2 and half of V4 are shaded, and all of V3. In the second a "
       "line joins x1 to a dot x2 in V2, and half of V3 and half of V4 are shaded. In the third a line goes on to a "
       "dot x3 in V3 and a quarter of V4 is shaded.")


@figure("d7-rmvl-embedding", size=(FULL, 2.0), panels=3, alt=ALT)
def embedding(*panels):
    for c, (shaded, k) in zip(panels, STEPS):
        for i in range(1, 5):
            band(c, C[i], C[i % 4 + 1], 0.2, color="ink", k=0.92)
        for i, p in C.items():
            c.circle(p, RAD, color="ink", fill="white", width=style.VECTOR)
        for i, halves in shaded.items():
            c.path(cut(C[i], RAD, *halves), color="accent", width=style.VECTOR, closed=True, fill="accent!30!white")
        for i in range(1, k):
            c.segment(X[i], X[i + 1], color="ink", width=1.6)
        for i in range(1, k + 1):
            c.point(X[i], f"x_{i}", pos={1: "left", 2: "right", 3: "right"}[i], r=R, size="footnotesize")
        for i, (dx, dy) in {1: (-0.6, 0.6), 2: (0.6, 0.6), 3: (0.6, -0.6), 4: (-0.6, -0.6)}.items():
            c.label((C[i][0] + dx, C[i][1] + dy), f"V_{i}", pos="center", size="footnotesize")
