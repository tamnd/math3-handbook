"""P8, Chapter 7, fig:mci-cone. The cone of the positive semidefinite 2 x 2 matrices, and the part between 0 and B.

The matrix with the rows (z + x, y) and (y, z - x) has the eigenvalues z + r and z - r with r = sqrt(x^2 + y^2). The
program draws the cone z >= r and the set of the points p with p >= 0 and p <= b by an own parallel projection, and
checks by eigenvalues that the points of the drawn curve belong to matrices X with least eigenvalue 0 for X and B - X.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AZ, EL = math.radians(-60), math.radians(14)
TOP = 2.0
b = np.array([0.5, 0.35, 2.0])


def flat(p):
    x, y, z = np.asarray(p, dtype=float).T
    along = np.cos(AZ) * x + np.sin(AZ) * y
    return np.array([-np.sin(AZ) * x + np.cos(AZ) * y, np.cos(EL) * z - np.sin(EL) * along]).T


def matrix(p):
    x, y, z = p
    return np.array([[z + x, y], [y, z - x]])


def turn(o, u, v):
    return (u[0] - o[0]) * (v[1] - o[1]) - (u[1] - o[1]) * (v[0] - o[0])


def hull(pts):
    pts = sorted(map(tuple, pts))
    out = []
    for run in (pts, pts[::-1]):
        part = []
        for p in run:
            while len(part) > 1 and turn(part[-2], part[-1], p) <= 0:
                part.pop()
            part.append(p)
        out += part[:-1]
    return out


T = np.linspace(0, 2 * math.pi, 241)
RIM = np.array([TOP * np.cos(T), TOP * np.sin(T), np.full_like(T, TOP)]).T
# the points with |v| = z and |v - (b_x, b_y)| = b_z - z, by the distance r in the direction (cos t, sin t)
R = (b[2] ** 2 - b[0] ** 2 - b[1] ** 2) / (2 * (b[2] - b[0] * np.cos(T) - b[1] * np.sin(T)))
MEET = np.array([R * np.cos(T), R * np.sin(T), R]).T
for p in list(MEET[::10]) + list(RIM[::10]):
    assert math.isclose(np.linalg.eigvalsh(matrix(p))[0], 0, abs_tol=1e-9)
for p in MEET[::10]:
    assert math.isclose(np.linalg.eigvalsh(matrix(b) - matrix(p))[0], 0, abs_tol=1e-9)
assert np.linalg.eigvalsh(matrix(b))[0] > 0

ALT = ("Two drawings in space. (a) A cone with its tip at the origin opens upwards around the vertical axis z. "
       "(b) The same kind of cone from the origin, and a cone that opens downwards from a point B above it. The two "
       "cones enclose a lens with the two tips 0 and B, and they meet in a tilted dashed ellipse.")


@figure("p8-mci-cone", size=(0.85 * FULL, 2.1), panels=2, share=False, alt=ALT)
def cone(p, q):
    zero = np.zeros(3)
    rim = flat(RIM)
    p.region(hull([*rim, *flat([zero])]), color="accent")
    p.curve([tuple(v) for v in rim], color="accent", width=1.0)
    edge = hull([*rim, *flat([zero])])
    k = edge.index(min(edge, key=lambda v: abs(v[0]) + abs(v[1])))
    tip = edge[k]
    p.segment(tip, edge[k - 1], color="accent", width=1.0)
    p.segment(tip, edge[(k + 1) % len(edge)], color="accent", width=1.0)
    p.point(tip, r=1.8)
    p.label(tip, "0", pos="below", size="footnotesize")
    q.region(hull([*flat(MEET), *flat([zero, b])]), color="accent")
    lens = hull([*flat(MEET), *flat([zero, b])])
    q.curve([*lens, lens[0]], color="accent", width=1.0)
    q.curve([tuple(v) for v in flat(MEET)], color="ink", width=0.9, dash="dashed")
    for v, word, pos in ((zero, "0", "below"), (b, "B", "above")):
        q.point(tuple(flat([v])[0]), r=1.8)
        q.label(tuple(flat([v])[0]), word, pos=pos, size="footnotesize")
    for c, length in ((p, 2.7), (q, 1.7)):
        for v, word, pos in (((1, 0, 0), "x", "right"), ((0, 1, 0), "y", "right"), ((0, 0, 1), "z", "above")):
            if c is q and word == "z":
                continue
            end = tuple(flat([np.array(v) * (length if word == "z" else 1.5)])[0])
            c.arrow((0.0, 0.0), end, color="muted", width=0.7)
            c.label(end, word, pos=pos, size="footnotesize")
    p.caption = r"$X \succeq 0$"
    q.caption = r"$0 \preceq X \preceq B$"
