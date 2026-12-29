"""G26, Chapter 11, fig:mnkp-blaschke. The cube, the octahedron, their Blaschke sum and their Minkowski sum.

C = [0, 1]^3 and O = conv{+-e1, +-e2, +-e3}. The Blaschke sum M = C # O of ex:mnkp-blaschke-cube is the convex hull
of the 24 points (+-alpha, +-1/sqrt2, 0) with the coordinates permuted, alpha = (sqrt5 - 1)/sqrt2, gamma =
sqrt(5/2). The program computes convex hulls in space by testing the planes through each three points. It checks
that M has 14 facets, six squares of area 1 with the normals +-e_i and eight hexagons of area sqrt3/2 with the
normals eps/sqrt3, so that S_M = S_C + S_O; that the volume of M is 5 sqrt10 / 3 - sqrt 2; and that C + O has 26
facets. Panel (a) shows C and O side by side, panel (b) shows M and panel (c) shows C + O, centred.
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


def farea(vs, n):
    return 0.5 * abs(sum(np.cross(vs[i], vs[(i + 1) % len(vs)]) for i in range(len(vs))) @ n)


def volume(facets):
    return sum(farea(vs, n) * (vs[0] @ n) for n, vs in facets) / 3


CUBE = [np.array(p, float) for p in itertools.product((0, 1), repeat=3)]
OCTA = [s * e for e in np.eye(3) for s in (1.0, -1.0)]
r2, r3 = math.sqrt(2), math.sqrt(3)
ALPHA, GAMMA = (math.sqrt(5) - 1) / r2, math.sqrt(2.5)

MV = []
for perm in set(itertools.permutations((0, 1, 2))):
    for sa, sb in itertools.product((1, -1), repeat=2):
        v = np.zeros(3)
        v[perm[0]], v[perm[1]] = sa * ALPHA, sb / r2
        MV.append(v)
assert len(MV) == 24

FC, FO, FM = hull3(CUBE), hull3(OCTA), hull3(MV)
FS = hull3([p - 0.5 + q for p in CUBE for q in OCTA])
assert len(FC) == 6 and len(FO) == 8 and len(FM) == 14 and len(FS) == 26
for n, vs in FM:
    if len(vs) == 4:
        assert abs(farea(vs, n) - 1) < 1e-9 and np.isclose(np.max(np.abs(n)), 1.0)
    else:
        assert len(vs) == 6 and abs(farea(vs, n) - r3 / 2) < 1e-9 and np.allclose(np.abs(n), 1 / r3)
        assert abs(vs[0] @ n - GAMMA / r3) < 1e-9
assert sorted(len(vs) for _, vs in FM) == [4] * 6 + [6] * 8
assert abs(volume(FM) - (5 * math.sqrt(10) / 3 - r2)) < 1e-9
assert abs(volume(FO) - 4 / 3) < 1e-9 and abs(volume(FC) - 1) < 1e-9
assert volume(FM) ** (2 / 3) > 1 + (4 / 3) ** (2 / 3)

VIEW = (-62.0, 20.0)
a_, e_ = map(math.radians, VIEW)
EYE = np.array((math.cos(e_) * math.cos(a_), math.cos(e_) * math.sin(a_), math.sin(e_)))
RIGHT = np.cross((0.0, 0.0, 1.0), EYE)
RIGHT /= np.linalg.norm(RIGHT)

ALT = ("Three panels of solids in space. First: a cube and, beside it, an octahedron. Second: the Blaschke sum, a "
       "solid with six small square faces, one on each axis, and eight large hexagonal faces between them, like a "
       "truncated octahedron with small squares. Third: the Minkowski sum of the cube and the octahedron, a rounder "
       "solid with 26 faces: six squares, eight triangles and twelve rectangles.")


def draw(ax, facets, shift=np.zeros(3), k=0.75):
    for n, vs in facets:
        front = float(n @ EYE) > 0
        ax.polygon3([v + shift for v in vs], fill="accent", k=k if front else 0.95, opacity=0.7, edge="ink",
                    width=0.5)


@figure("g26-mnkp-blaschke", size=(FULL, 1.9), panels=3, share=True, ratios=(1.6, 1.0, 1.0), view=VIEW, alt=ALT)
def blaschkefig(a, b, c):
    draw(a, [(n, vs - 0.5) for n, vs in FC], shift=-1.25 * RIGHT)
    draw(a, FO, shift=1.25 * RIGHT)
    a.label(-1.25 * RIGHT - 0.95 * np.array((0, 0, 1.0)), "C", pos="below", size="footnotesize")
    a.label(1.25 * RIGHT - 1.15 * np.array((0, 0, 1.0)), "O", pos="below", size="footnotesize")
    draw(b, FM)
    draw(c, FS)
