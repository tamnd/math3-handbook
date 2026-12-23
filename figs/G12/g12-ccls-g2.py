"""G12, Chapter 10, fig:ccls-g2.

Left: the twelve roots of G2, with the six long roots of SU(3). Right: the seven weights 0, +-theta_j.

The program computes the derivations of the octonions, takes a torus of the subgroup that fixes e_1, and checks that the
eigenvalues on R^7 and on the derivations are the weights and the roots of the picture.
"""

import numpy as np

from _ccls import mul
from _mtor import flat
from mhb.figlib import FULL, figure

U = np.eye(8)
THETA = np.eye(3) - 1 / 3
LONG = [THETA[j] - THETA[k] for j in range(3) for k in range(3) if j != k]
SHORT = [s * t for t in THETA for s in (1, -1)]
rows = []
for i in range(8):
    for j in range(8):
        p = mul(U[i], U[j])
        for k in range(8):
            r = np.zeros((8, 8))
            r[k] += p                                   # D(e_i e_j)
            for m in range(8):
                r[m, i] -= mul(U[m], U[j])[k]           # D(e_i) e_j
                r[m, j] -= mul(U[i], U[m])[k]           # e_i D(e_j)
            rows.append(r.ravel())
_, s, vh = np.linalg.svd(np.array(rows))
DER = vh[int(np.sum(s > 1e-9)):].reshape(-1, 8, 8)
assert len(DER) == 14
t = np.array([0.9, 0.35, -1.25])
X = np.zeros((8, 8))
PLANES = [(2, 3), (4, 5), (6, 7)]
best = None
for sg in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)):
    Y = np.zeros((8, 8))
    for (a, b), w, e in zip(PLANES, t, sg):
        assert np.allclose(np.abs(mul(U[1], U[a])), U[b])
        Y[b, a], Y[a, b] = e * w, -e * w
    c = np.linalg.lstsq(DER.reshape(14, -1).T, Y.ravel(), rcond=None)
    if np.allclose(DER.reshape(14, -1).T @ c[0], Y.ravel()):
        best = Y
assert best is not None and np.allclose(best[:, 1], 0)
want = np.sort([w @ t for w in SHORT] + [0, 0])
assert np.allclose(np.sort(np.linalg.eigvals(best).imag), want, atol=1e-7)
A = DER.reshape(14, -1).T
ad = np.stack([np.linalg.lstsq(A, (best @ d - d @ best).ravel(), rcond=None)[0] for d in DER], axis=1)
assert np.allclose(np.sort(np.linalg.eigvals(ad).imag), np.sort([w @ t for w in LONG + SHORT] + [0, 0]), atol=1e-7)
assert np.allclose([v @ v for v in LONG], 2) and np.allclose([v @ v for v in SHORT], 2 / 3)
ALT = ("Left twelve arrows from one point at angles of 30 degrees, in turn long and short. On the right a hexagon of six "
       "points with a seventh point in its center.")
NAMES = [r"\theta_1", r"\theta_2", r"\theta_3"]


@figure("g12-ccls-g2", size=(FULL, 2.6), panels=2, alt=ALT)
def picture(a, b):
    for v in LONG:
        a.path([(0, 0), flat(v)], color="ink", width=0.8, arrow="->")
    for v in SHORT:
        a.path([(0, 0), flat(v)], color="accent", width=1.3, arrow="->")
    a.point((0, 0), r=1.4)
    a.label(flat(THETA[0] - THETA[1]), r"\theta_1 - \theta_2", pos="above", gap=5, size="footnotesize")
    ring = sorted((flat(v) for v in SHORT), key=lambda p: np.arctan2(p[1], p[0]))
    b.path(ring, closed=True, color="light", width=0.6)
    b.point((0, 0), r=2.2)
    b.label((0, 0), "0", pos="right", gap=4)
    for c in (a, b):
        for t0, name in zip(THETA, NAMES):
            for s, sign in ((1, ""), (-1, "-")):
                p = s * flat(t0)
                if c is b:
                    c.point(p, color="accent", r=2.4)
                if c is b or s == 1:
                    c.label(p, sign + name, pos=float(np.degrees(np.arctan2(p[1], p[0]))), gap=5, color="accent",
                            size="footnotesize")
    a.caption, b.caption = "the roots", "the weights on $\\mathbb{R}^7$"
