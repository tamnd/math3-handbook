"""G5, Chapter 8, fig:cell-opening. Two cell structures on the sphere.

(a) The icosahedron with the vertices (0, +-1, +-phi) and their cyclic shifts, turned and drawn by orthogonal
projection: the faces seen from the front are shaded by the angle of their normal, and the hidden edges are dashed.
(b) The sphere with one 0-cell v at the south pole and one 2-cell, the rest, drawn as in fig:cw-sphere-cells. The
program finds the faces of the icosahedron as the planes that leave all vertices on one side, and checks the counts
12, 30, 20 and that both alternating counts are 2.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

PHI = (1 + 5 ** 0.5) / 2

V = set()
for s1, s2 in itertools.product((1, -1), repeat=2):
    x, y, z = 0, s1, s2 * PHI
    V |= {(x, y, z), (z, x, y), (y, z, x)}
V = np.array(sorted(V), dtype=float) / np.sqrt(1 + PHI ** 2)

# the faces: triples of vertices whose plane leaves all twelve on one side
FACES = []
for i, j, k in itertools.combinations(range(12), 3):
    n = np.cross(V[j] - V[i], V[k] - V[i])
    d = V @ n - V[i] @ n
    if d.max() < 1e-9 or d.min() > -1e-9:
        FACES.append((i, j, k))
EDGES = {tuple(sorted(e)) for f in FACES for e in itertools.combinations(f, 2)}
assert (len(V), len(EDGES), len(FACES)) == (12, 30, 20)
assert len(V) - len(EDGES) + len(FACES) == 2
assert 1 - 0 + 1 == 2                      # one 0-cell and one 2-cell

a, b = np.radians(15), np.radians(-72)
RZ = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
RX = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
W = V @ (RX @ RZ).T                         # the viewer looks along +y
P = W[:, [0, 2]]
LIGHT = np.array([-0.35, -0.75, 0.55]) / np.linalg.norm([-0.35, -0.75, 0.55])

ALT = ("Two pictures. An icosahedron, a solid with twenty triangular faces, shaded, with its hidden edges dashed. A "
       "sphere with one point v at the bottom and the rest marked as one cell e two.")


def ell(c, cx, cy, rx, ry, a0, a1, **kw):
    t = np.radians(np.linspace(a0, a1, 120))
    c.path(np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1), **kw)


@figure("g5-cell-opening", size=(FULL * 0.8, 1.7), panels=2, alt=ALT)
def plot(a, b):
    front = set()
    for f in FACES:
        n = np.cross(W[f[1]] - W[f[0]], W[f[2]] - W[f[0]])
        if n @ W[list(f)].mean(axis=0) < 0:
            n = -n
        n /= np.linalg.norm(n)
        if n[1] < -1e-9:
            a.region(P[list(f)], color="accent", k=0.85 - 0.45 * max(n @ LIGHT, 0))
            front |= {tuple(sorted(e)) for e in itertools.combinations(f, 2)}
    for i, j in EDGES:
        if (i, j) in front:
            a.segment(P[i], P[j], color="ink", width=0.7)
        else:
            a.segment(P[i], P[j], color="muted", width=0.4, dash="dashed")
    a.view(-1.15, 1.15, -1.15, 1.15)

    t = np.linspace(0, 2 * np.pi, 145)[:-1]
    b.region(np.stack([np.cos(t), np.sin(t)], axis=1), color="accent", k=0.92)
    b.circle((0, 0), 1.0, color="ink", width=0.8)
    ell(b, 0, 0, 1.0, 0.3, 180, 360, color="muted", width=0.5)
    ell(b, 0, 0, 1.0, 0.3, 0, 180, color="muted", width=0.5, dash="dashed")
    b.point((0, -1.0), "v", pos="below", r=2.4, color="accent", lcolor="ink", size="footnotesize")
    b.label((0, 0.5), "e^2", pos="center", size="footnotesize")
    b.view(-1.15, 1.15, -1.15, 1.15)
