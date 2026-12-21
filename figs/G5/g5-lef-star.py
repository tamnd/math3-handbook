"""G5, Chapter 12, fig:lef-star. The open star of a vertex, and the star condition.

(a) A triangulated disc: the vertex v at the origin, a ring of 6 vertices at radius 1 (angles 60 k degrees) and a ring
of 12 at radius 2 (angles 30 k degrees), with 6 triangles at v and 18 between the rings. The open star of v, the
inner hexagon without its outer edges, is shaded, and those outer edges are dashed. (b) The star condition: on the
left the star of v, on the right the larger star of the vertex g(v) in a second complex, and the blob f(St v)
inside it. The program checks that the triangulation has Euler characteristic 1, that each edge lies in one or two
triangles, and that the blob lies inside the open hexagon on the right.
"""

import math
from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure


def cr(u, v):
    return u[0] * v[1] - u[1] * v[0]


def ring(r, n, off=0.0):
    return [np.array([r * math.cos(math.radians(off + 360 * k / n)), r * math.sin(math.radians(off + 360 * k / n))])
            for k in range(n)]


V = [np.zeros(2)] + ring(1, 6) + ring(2, 12)
R1 = lambda k: 1 + k % 6
R2 = lambda k: 7 + k % 12
TRI = [(0, R1(k), R1(k + 1)) for k in range(6)]
for k in range(6):
    TRI += [(R1(k), R2(2 * k), R2(2 * k + 1)), (R1(k), R2(2 * k + 1), R1(k + 1)),
            (R1(k + 1), R2(2 * k + 1), R2(2 * k + 2))]
EDGES = {tuple(sorted(e)) for t in TRI for e in combinations(t, 2)}
assert len(V) - len(EDGES) + len(TRI) == 1
for e in EDGES:
    assert sum(set(e) <= set(t) for t in TRI) in (1, 2)
for t in TRI:
    p, q, r = (V[i] for i in t)
    assert abs(cr(q - p, r - p)) > 1e-9

HEX = [V[R1(k)] for k in range(6)]


def inside_hex(p, c, s):
    pts = [c + s * h for h in HEX]
    return all(cr(pts[(k + 1) % 6] - pts[k], p - pts[k]) > 0 for k in range(6))


C_R, S_R = np.array([4.6, 0.0]), 1.55
T = np.linspace(0, 2 * math.pi, 120, endpoint=False)
BLOB = np.stack([C_R[0] + 0.15 + 0.8 * np.cos(T) + 0.12 * np.cos(3 * T),
                 C_R[1] - 0.05 + 0.6 * np.sin(T) + 0.1 * np.sin(2 * T)], axis=1)
assert all(inside_hex(p, C_R, S_R) for p in BLOB)
assert inside_hex(C_R, C_R, S_R)
assert inside_hex(C_R + np.array([0.85, 0.3]), C_R, S_R) and not inside_hex(C_R + np.array([1.45, 0.95]), C_R, S_R)

ALT = ("Two pictures. Left: a disc cut into triangles round a central vertex v; the six triangles at v form a "
       "shaded hexagon whose outer edges are dashed, since they do not belong to the open star. Right: the star of "
       "v on the left, an arrow f, and a larger shaded star of the vertex g of v on the right, which contains the "
       "image f of the star of v, drawn as a darker blob.")


@figure("g5-lef-star", size=(FULL * 0.9, 2.0), panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def plot(a, b):
    a.region(HEX, k=0.78)
    for i, j in sorted(EDGES):
        outer = i >= 1 and j >= 1 and i <= 6 and j <= 6
        a.segment(V[i], V[j], color="muted" if not outer else "accent", width=0.5 if not outer else 0.8,
                  dash="dashed" if outer else "solid")
    for p in V[1:]:
        a.point(p, r=1.2, color="muted")
    a.point(V[0], "v", pos="above right", r=2.0)
    a.view(-2.2, 2.2, -2.1, 2.1)

    left = [h for h in HEX]
    b.region(left, k=0.78)
    b.polygon(left, color="accent", width=0.8, dash="dashed")
    for h in HEX:
        b.segment((0, 0), h, color="muted", width=0.5)
    b.point((0, 0), "v", pos="above right", r=2.0)
    b.label((0, -1.05), r"\operatorname{St} v", pos="below", size="footnotesize")
    right = [C_R + S_R * h for h in HEX]
    b.region(right, k=0.85)
    b.polygon(right, color="accent", width=0.8, dash="dashed")
    for h in right:
        b.segment(C_R, h, color="muted", width=0.5)
    b.region(BLOB, k=0.55, edge="accent", width=0.9)
    b.point(C_R, r=2.0)
    b.label(C_R, "g(v)", pos="above right", size="footnotesize")
    b.segment(C_R + np.array([0.85, 0.3]), C_R + np.array([1.45, 0.95]), color="ink", width=0.5)
    b.label(C_R + np.array([1.45, 0.95]), r"f(\operatorname{St} v)", pos="above right", size="footnotesize")
    b.label(C_R + np.array([0, -1.45]), r"\operatorname{St} g(v)", pos="below", size="footnotesize")
    b.arrow((1.15, 0.35), (2.75, 0.35), label="f", pos="above", at=0.5)
    b.view(-1.2, 7.3, -1.9, 1.7)
