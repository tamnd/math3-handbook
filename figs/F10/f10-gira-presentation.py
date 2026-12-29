"""F10, Chapter 4, fig:gira-presentation. The triangle as a quotient of a sum of generators.

The triangle X has vertices 0, 1, 2 and edges e_k from k to k + 1 mod 3. The sum A has one copy of y(V) for each
vertex and one copy of y(E) for each edge, so 3 + 3 * 2 = 9 vertices and 3 edges. The relations B have one copy of
y(V) for each pair of an edge and an end, so 6 vertices and no edge. The program computes the coequalizer of
u, v : B -> A by a union of classes on the vertices of A and checks the sizes (9, 3), (6, 0) and (3, 3).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

VX = [0, 1, 2]
EDGES = {k: (k, (k + 1) % 3) for k in VX}
A_V = [("v", k) for k in VX] + [("e", k, end) for k in EDGES for end in ("s", "t")]
A_E = [("e", k) for k in EDGES]
B_V = [(k, end) for k in EDGES for end in ("s", "t")]
u = {(k, end): ("v", EDGES[k][0 if end == "s" else 1]) for k, end in B_V}
v = {(k, end): ("e", k, end) for k, end in B_V}

parent = {x: x for x in A_V}


def find(x):
    while parent[x] != x:
        x = parent[x]
    return x


for b in B_V:
    parent[find(v[b])] = find(u[b])
CLASSES = {find(x) for x in A_V}
QE = {find(("e", k, "s")): None for k in EDGES}
assert (len(A_V), len(A_E)) == (9, 3)
assert (len(B_V), 0) == (6, 0)
assert (len(CLASSES), len(A_E)) == (3, 3)
for k, (s, t) in EDGES.items():           # the quotient is the triangle
    assert find(("e", k, "s")) == ("v", s) and find(("e", k, "t")) == ("v", t)

ALT = ("Three panels. In the first, three single dots sit at the corners of a triangle, and three separate arrows, "
       "each with a dot at both ends, sit outside the three sides. In the second, the same pieces appear with six "
       "dashed lines, each from an end of an arrow to the nearest corner dot. In the third, a triangle with three "
       "dots and three arrows.")

CORNER = {k: np.array([math.cos(math.radians(90 + 120 * k)), math.sin(math.radians(90 + 120 * k))]) for k in VX}
PUSH = 0.42


def pieces(c, dashed):
    for k in VX:
        c.point(CORNER[k], color="ink", r=1.9)
    for k, (s, t) in EDGES.items():
        mid = (CORNER[s] + CORNER[t]) / 2
        out = mid / np.linalg.norm(mid)
        p = CORNER[s] + 0.2 * (CORNER[t] - CORNER[s]) + PUSH * out
        q = CORNER[s] + 0.8 * (CORNER[t] - CORNER[s]) + PUSH * out
        d = (q - p) / np.linalg.norm(q - p)
        c.arrow(p + 0.07 * d, q - 0.09 * d, color="accent", width=0.9)
        c.point(p, color="accent", r=1.6)
        c.point(q, color="accent", r=1.6)
        if dashed:
            c.segment(p, CORNER[s], color="muted", dash="dashed", width=0.7)
            c.segment(q, CORNER[t], color="muted", dash="dashed", width=0.7)


@figure("f10-gira-presentation", size=(FULL * 0.95, 1.9), panels=3, alt=ALT)
def presentation(a, b, c):
    for cv in (a, b, c):
        cv.view(-1.35, 1.35, -1.0, 1.45)
    pieces(a, False)
    a.caption = f"$A$: {len(A_V)} vertices, {len(A_E)} edges"
    pieces(b, True)
    b.caption = f"$B$: {len(B_V)} relations"
    for k, (s, t) in EDGES.items():
        d = (CORNER[t] - CORNER[s]) / np.linalg.norm(CORNER[t] - CORNER[s])
        c.arrow(CORNER[s] + 0.1 * d, CORNER[t] - 0.12 * d, color="accent", width=0.9)
    for k in VX:
        c.point(CORNER[k], color="ink", r=1.9)
    c.caption = f"the quotient: {len(CLASSES)} vertices, {len(A_E)} edges"
