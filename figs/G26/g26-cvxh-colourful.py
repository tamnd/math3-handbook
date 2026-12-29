"""G26, Chapter 1, fig:cvxh-colourful. Three coloured triangles that contain the origin, and a rainbow triangle that
contains it too.

The colour classes are A_0, A_1, A_2, three points each, and the origin lies inside each of the three triangles. The
program checks this, searches the 27 rainbow triangles (one corner of each colour), keeps those that contain the
origin and draws the one whose least angle is largest. It also draws a rainbow triangle that misses the origin and has no
corner in common with the first one.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure, tint

A = [
    [(3.0, 0.4), (-1.6, 2.6), (-1.0, -2.6)],
    [(2.2, 2.4), (-3.0, 0.2), (0.6, -2.9)],
    [(0.2, 3.0), (-2.6, -1.2), (2.6, -1.6)],
]
COLS = ("series1", "series2", "series3")


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def holds(t, q=(0.0, 0.0)):
    s = [cross(t[i], t[(i + 1) % 3], q) for i in range(3)]
    return all(v > 0 for v in s) or all(v < 0 for v in s)


assert all(holds(t) for t in A)
GOOD = [t for t in product(*A) if holds(t)]
BAD = [t for t in product(*A) if not holds(t)]
assert GOOD and BAD


def minangle(t):
    out = []
    for i in range(3):
        o, a, b = t[i], t[(i + 1) % 3], t[(i + 2) % 3]
        u = (a[0] - o[0], a[1] - o[1])
        v = (b[0] - o[0], b[1] - o[1])
        out.append(abs(math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1])))
    return min(out)


R = max(GOOD, key=minangle)
MISS = max((t for t in BAD if not set(t) & set(R)), key=minangle)

ALT = ("Nine points in three colours, three of each colour. The triangle of each colour is drawn with thin lines, and "
       "the origin, marked as a small circle, lies inside all three. A thick triangle with one corner of each colour "
       "also contains the origin. A dashed triangle with one corner of each colour misses it.")


@figure("g26-cvxh-colourful", size=(FULL * 0.5, 2.2), alt=ALT)
def colourful(c):
    c.view(-3.6, 3.6, -3.4, 3.6)
    for t, col in zip(A, COLS):
        c.polygon(t, color=col, width=0.6)
    c.polygon(list(R), color="ink", width=1.4, fill=tint("ink", 0.85))
    c.polygon(list(MISS), color="muted", width=0.8, dash="dashed")
    for t, col in zip(A, COLS):
        for p in t:
            c.point(p, color=col, r=2.0)
    c.point((0, 0), "0", pos="below left", hollow=True, r=1.6)
