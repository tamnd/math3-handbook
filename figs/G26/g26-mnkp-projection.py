"""G26, Chapter 11, fig:mnkp-projection. Three bodies inside their projection bodies.

Panel (a): the cube C = [0, 1]^3 inside Pi C = [-1, 1]^3. Panel (b): the octahedron O = conv{+-e_i} inside the
rhombic dodecahedron Pi O, the sum of the four segments [-eps/2, eps/2] with eps_1 = 1. Panel (c): the regular
tetrahedron T with the vertices (1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1) inside Pi T = 2 Pi O. Each
projection body is drawn light, the body itself darker. The program builds each projection body from its
generating segments and checks, on 200 unit vectors u, that its support value h(u) is the area of the shadow of the
body on the plane u-perp, found as the convex hull of the projected vertices. It checks the volumes 8, 16 and 128 and
that Pi T = 2 Pi O.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure


def hull3(pts):
    """The facets of the convex hull of points in space: a list of (normal, vertices in the positive order)."""
    P = np.unique(np.round(np.asarray(pts, float), 12), axis=0)
    found = {}
    for i, j, k in itertools.combinations(range(len(P)), 3):
        n = np.cross(P[j] - P[i], P[k] - P[i])
        if np.linalg.norm(n) < 1e-9:
            continue
        n = n / np.linalg.norm(n)
        s = P @ n - P[i] @ n
        if np.all(s <= 1e-9):
            pass
        elif np.all(s >= -1e-9):
            n = -n
        else:
            continue
        key = tuple(np.round(n, 9))
        if key not in found:
            d = P[i] @ n
            vs = P[np.abs(P @ n - d) < 1e-9]
            c = vs.mean(axis=0)
            e1 = vs[0] - c
            e1 /= np.linalg.norm(e1)
            e2 = np.cross(n, e1)
            vs = sorted(vs, key=lambda v: math.atan2((v - c) @ e2, (v - c) @ e1))
            found[key] = (n, np.array(vs))
    return list(found.values())


def volume(facets):
    return sum(0.5 * abs(sum(np.cross(vs[i], vs[(i + 1) % len(vs)]) for i in range(len(vs))) @ n) * (vs[0] @ n)
               for n, vs in facets) / 3


def hull2_area(pts):
    pts = sorted(set((round(x, 12), round(y, 12)) for x, y in pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out

    h = half(pts)[:-1] + half(pts[::-1])[:-1]
    return 0.5 * abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(h, h[1:] + h[:1])))


def zonotope(gens):
    """The vertices of sum [-g, g]: all sums of +-g (the hull keeps the true vertices)."""
    return [sum(s * g for s, g in zip(signs, gens)) for signs in itertools.product((1, -1), repeat=len(gens))]


def shadow(verts, u):
    w = np.array((1.0, 0.0, 0.0)) if abs(u[0]) < 0.9 else np.array((0.0, 1.0, 0.0))
    e1 = np.cross(u, w)
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    return hull2_area([(v @ e1, v @ e2) for v in verts])


CUBE = [np.array(p, float) for p in itertools.product((0, 1), repeat=3)]
OCTA = [s * e for e in np.eye(3) for s in (1.0, -1.0)]
TETRA = [np.array(p, float) for p in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
EPS = [np.array((1.0, a, b)) for a, b in itertools.product((1, -1), repeat=2)]

GENS = {"C": [e for e in np.eye(3)], "O": [e / 2 for e in EPS], "T": TETRA}
BODIES = {"C": CUBE, "O": OCTA, "T": TETRA}
PI = {k: zonotope(g) for k, g in GENS.items()}

rng = np.random.default_rng(11)
for _ in range(200):
    u = rng.normal(size=3)
    u /= np.linalg.norm(u)
    for k in "COT":
        h = max(float(v @ u) for v in PI[k])
        assert abs(h - shadow(BODIES[k], u)) < 1e-9, (k, h)

F = {k: hull3(PI[k]) for k in "COT"}
assert len(F["C"]) == 6 and len(F["O"]) == 12 and len(F["T"]) == 12
assert abs(volume(F["C"]) - 8) < 1e-9 and abs(volume(F["O"]) - 16) < 1e-9 and abs(volume(F["T"]) - 128) < 1e-9
pt = sorted(map(tuple, np.round([v for _, vs in F["T"] for v in vs], 9)))
po = sorted(map(tuple, np.round([2 * v for _, vs in F["O"] for v in vs], 9)))
assert pt == po

VIEW = (-70.0, 18.0)
a_, e_ = map(math.radians, VIEW)
EYE = np.array((math.cos(e_) * math.cos(a_), math.cos(e_) * math.sin(a_), math.sin(e_)))

ALT = ("Three panels of solids in space, each with a small dark solid inside a large light one. First: the unit cube "
       "in one corner of the cube with side 2 centred at the origin. Second: an octahedron inside a rhombic "
       "dodecahedron, a solid with twelve rhombic faces. Third: a regular tetrahedron inside a rhombic dodecahedron "
       "twice as large as the one before, drawn at a smaller scale.")


def draw(ax, facets, k, opacity, width):
    for n, vs in facets:
        front = float(n @ EYE) > 0
        ax.polygon3(vs, fill="accent", k=k if front else min(0.97, k + 0.1), opacity=opacity, edge="ink", width=width)


@figure("g26-mnkp-projection", size=(FULL, 2.0), panels=3, share=False, view=VIEW, alt=ALT)
def projectionfig(a, b, c):
    for ax, k in zip((a, b, c), "COT"):
        draw(ax, hull3(BODIES[k]), 0.45, 0.9, 0.6)
        draw(ax, F[k], 0.92, 0.35, 0.4)
