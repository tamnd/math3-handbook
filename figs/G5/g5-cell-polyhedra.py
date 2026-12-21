"""G5, Chapter 8, fig:cell-polyhedra. The five Platonic solids with their counts.

Each solid is built from its vertices: the faces are the planes that leave all vertices on one side and hold at least
three of them, and the edges are the sides of the faces. Each solid is turned by a fixed rotation and drawn by
orthogonal projection. A face whose outward normal points to the viewer is shaded by the angle of its normal, and the
edges of the hidden faces are dashed. Under each solid stands V - E + F. The program checks the counts of the caption
and that each alternating sum is 2.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

PHI = (1 + 5 ** 0.5) / 2


def cyclic(p):
    x, y, z = p
    return [(x, y, z), (z, x, y), (y, z, x)]


def signs(p):
    out = set()
    for s in itertools.product((1, -1), repeat=3):
        out.add(tuple(a * b for a, b in zip(s, p)))
    return sorted(out)


def solid(name):
    if name == "tetrahedron":
        v = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    elif name == "cube":
        v = signs((1, 1, 1))
    elif name == "octahedron":
        v = [tuple(s * e for e in row) for row in np.eye(3) for s in (1, -1)]
    elif name == "dodecahedron":
        v = signs((1, 1, 1)) + [q for p in signs((0, 1 / PHI, PHI)) for q in cyclic(p)]
    else:
        v = [q for p in signs((0, 1, PHI)) for q in cyclic(p)]
    v = np.array(sorted(set(v)), dtype=float)
    return v / np.linalg.norm(v[0])


def faces(v):
    """The faces of the convex hull of v, each as a list of vertex indices in cyclic order."""
    out = {}
    for i, j, k in itertools.combinations(range(len(v)), 3):
        n = np.cross(v[j] - v[i], v[k] - v[i])
        if np.linalg.norm(n) < 1e-9:
            continue
        n = n / np.linalg.norm(n)
        d = v @ n - v[i] @ n
        if d.max() < 1e-9:
            n, d = -n, -d
        elif d.min() > -1e-9:
            pass
        else:
            continue
        on = tuple(sorted(np.where(np.abs(d) < 1e-9)[0]))
        out[on] = n
    res = []
    for on, n in out.items():
        c = v[list(on)].mean(axis=0)
        u = v[on[0]] - c
        u /= np.linalg.norm(u)
        w = np.cross(n, u)
        ang = [np.arctan2((v[q] - c) @ w, (v[q] - c) @ u) for q in on]
        res.append([on[q] for q in np.argsort(ang)])
    return res


def edges(fs):
    return {tuple(sorted((f[i], f[(i + 1) % len(f)]))) for f in fs for i in range(len(f))}


def rotation(a, b):
    ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b)
    rz = np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1]])
    rx = np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]])
    return rx @ rz


NAMES = ["tetrahedron", "cube", "octahedron", "dodecahedron", "icosahedron"]
COUNTS = {"tetrahedron": (4, 6, 4), "cube": (8, 12, 6), "octahedron": (6, 12, 8), "dodecahedron": (20, 30, 12),
          "icosahedron": (12, 30, 20)}
SOLIDS = {}
for nm in NAMES:
    vv = solid(nm)
    ff = faces(vv)
    ee = edges(ff)
    assert (len(vv), len(ee), len(ff)) == COUNTS[nm], (nm, len(vv), len(ee), len(ff))
    assert len(vv) - len(ee) + len(ff) == 2
    SOLIDS[nm] = (vv, ff, ee)

R = rotation(np.radians(20), np.radians(-70))    # the view direction is the y axis of the turned solid
VIEW = np.array([0.0, -1.0, 0.0])                # the viewer looks along +y from y = -infinity

ALT = ("Five convex solids in a row, shaded, with the hidden edges dashed: a tetrahedron, a cube, an octahedron, a "
       "dodecahedron and an icosahedron. Under them stand the counts 4 - 6 + 4, 8 - 12 + 6, 6 - 12 + 8, "
       "20 - 30 + 12 and 12 - 30 + 20.")


def draw(c, v, fs, es):
    w = v @ R.T
    p = w[:, [0, 2]]
    vis = set()
    for f in fs:
        n = np.cross(w[f[1]] - w[f[0]], w[f[2]] - w[f[0]])
        if n @ w[f].mean(axis=0) < 0:
            n = -n
        n /= np.linalg.norm(n)
        if n @ VIEW > 1e-9:
            vis.add(tuple(f))
            light = n @ np.array([-0.35, -0.75, 0.55]) / np.linalg.norm([-0.35, -0.75, 0.55])
            c.region(p[f], color="accent", k=0.85 - 0.45 * max(light, 0))
    front = {tuple(sorted((f[i], f[(i + 1) % len(f)]))) for f in vis for i in range(len(f))}
    for i, j in es:
        if (i, j) in front:
            c.segment(p[i], p[j], color="ink", width=0.7)
        else:
            c.segment(p[i], p[j], color="muted", width=0.4, dash="dashed")


@figure("g5-cell-polyhedra", size=(FULL, 1.45), panels=5, alt=ALT)
def plot(*cs):
    for c, nm in zip(cs, NAMES):
        v, fs, es = SOLIDS[nm]
        draw(c, v, fs, es)
        V, E, F = COUNTS[nm]
        c.label((0, -1.3), f"{V} - {E} + {F}", pos="center", size="footnotesize")
        c.view(-1.15, 1.15, -1.5, 1.1)
