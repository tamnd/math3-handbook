"""D3, Chapter 12, fig:kur-thomassen. Case 1 of lem:kur-extend-embedding: pulling the vertex z apart into x and y.

The cycle C is drawn as a polygon with seven vertices on a circle: the neighbours x_1, ..., x_4 of x at 150, 30,
-45 and -135 degrees (dots), and three neighbours of y at 65, 90 and 115 degrees (squares). The path P_1 of C from
x_1 to x_2 through the top contains no other vertex of X, and all squares lie on it. (a) z at the center, joined to
all seven. (b) x near the center, joined to x_1, ..., x_4; y above it, joined to x and to the three squares. The
method: the program checks that the squares lie on P_1 and that no two straight edges of panel (b) cross.
"""

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402


def on(a, r=1.0):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


XA, YA = [150, 30, -45, -135], [65, 90, 115]
ANGLES = sorted(XA + YA, key=lambda a: a % 360)
CPOS = [on(a) for a in ANGLES]
P1 = [a for a in ANGLES if 30 <= a % 360 <= 150]
assert set(YA) <= set(P1) and [a for a in P1 if a in XA] == [30, 150]

X, Y = (0.0, -0.2), (0.0, 0.4)
EDGES_B = [(X, on(a)) for a in XA] + [(Y, on(a)) for a in YA] + [(X, Y)]
EDGES_B += [(CPOS[i], CPOS[(i + 1) % len(CPOS)]) for i in range(len(CPOS))]


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def cross(e, f):
    if set(e) & set(f):
        return False
    a, b, c, d = *e, *f
    return orient(a, b, c) * orient(a, b, d) < 0 and orient(c, d, a) * orient(c, d, b) < 0


assert not any(cross(e, f) for e, f in combinations(EDGES_B, 2))


def square(c, p, s=0.05):
    c.polygon([(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)],
              fill="ink", color="ink", width=style.CTRL)


ALT = ("Two panels with the same seven vertices on a circle C: four dots x 1 to x 4 and three squares on the arc "
       "P 1 at the top, between x 1 and x 2. (a) A vertex z at the center is joined to all seven. (b) The vertex z "
       "is now x, joined to the four dots. A new vertex y sits above x, joined to x and to the three squares, and "
       "no edges cross.")


@figure("d3-kur-thomassen", size=(4.6, 2.2), panels=2, alt=ALT)
def thomassen(a, b):
    for c in (a, b):
        for i in range(len(CPOS)):
            p, q = CPOS[i], CPOS[(i + 1) % len(CPOS)]
            top = ANGLES[i] in P1 and ANGLES[(i + 1) % len(ANGLES)] in P1
            edge(c, p, q, color="accent" if top else "ink", width=style.CURVE if top else style.VECTOR)
        c.label(on(-90, 1.0), "C", pos="below")
        c.label(on(90, 1.0), "P_1", pos="above", color="accent")
    for t in XA + YA:
        edge(a, (0.0, 0.0), on(t), width=style.VECTOR)
    a.point((0.0, 0.0), "z", pos="below", r=2.4)
    for p, q in EDGES_B[:len(XA) + len(YA) + 1]:
        edge(b, p, q, width=style.VECTOR)
    b.point(X, "x", pos="below", r=2.4)
    b.point(Y, "y", pos=0, r=2.4)
    for c in (a, b):
        for k, t in enumerate(XA):
            c.point(on(t), f"x_{k + 1}", pos=t, r=2.4)
        for t in YA:
            square(c, on(t))
