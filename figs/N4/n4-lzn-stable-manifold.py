"""N4, Chapter 9, fig:lzn-stable-manifold. The stable and unstable manifolds of a saddle.

The damped Duffing equation x' = y, y' = x - x^3 - y/4 has a saddle at the origin, with the linearization
[[0, 1], [1, -1/4]], and two sinks at (+-1, 0). The stable manifold (accent) is the curve of points that tend to the
saddle; it winds between the two basins. The unstable manifold (dashed accent) leaves the saddle and spirals into the
sinks. Near the origin both are tangent to the eigenvector lines of the linearization (muted, dashed). The branches
come from alg:lzn-unstable-manifold: a small step along an eigenvector, then the Runge-Kutta method forward (unstable)
or backward (stable). The program checks the eigenvalues, the tangency and that the unstable branches end at the
sinks.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, pieces, rk4

from mhb.figlib import FULL, figure, style

D = 0.25
BOX = (-2.0, 2.0, -1.5, 1.5)
A = np.array([[0.0, 1.0], [1.0, -D]])


def f(t, z):
    x, y = z
    return [y, x - x ** 3 - D * y]


def back(t, z):
    if max(abs(z[0]), abs(z[1])) > 4:
        return [0.0, 0.0]
    return [-q for q in f(t, z)]


w, V = np.linalg.eig(A)
w, V = w.real, V.real
assert np.allclose(sorted(w), [(-D - math.sqrt(D * D + 4)) / 2, (-D + math.sqrt(D * D + 4)) / 2])
for p in ((1.0, 0.0), (-1.0, 0.0)):
    assert np.all(np.linalg.eigvals([[0, 1], [1 - 3 * p[0] ** 2, -D]]).real < 0)
VS, VU = V[:, np.argmin(w)], V[:, np.argmax(w)]
EPS = 1e-6
UNST = [rk4(f, s * EPS * VU, 0.0, 130.0, 26000)[1] for s in (1, -1)]
ends = sorted(round(float(u[-1][0]), 4) for u in UNST)
assert ends == [-1.0, 1.0], ends
STAB = [rk4(back, s * EPS * VS, 0.0, 14.0, 5600)[1][::-1] for s in (1, -1)]
for br, v in ((STAB, VS), (UNST, VU)):
    for b in br:
        for p in b:
            r = math.hypot(*p)
            if 1e-5 < r < 0.05:
                assert abs(p[0] * v[1] - p[1] * v[0]) / r < 0.05
STARTS = [(-0.6, 1.5), (0.6, -1.5), (1.4, 1.5), (-1.4, -1.5)]
ORB = [rk4(f, np.array(p), 0.0, 40.0, 8000)[1][::4] for p in STARTS]
UNST = [u[:8000:2] for u in UNST]

ALT = ("The plane of x and y from -2 to 2 and -1.5 to 1.5. An open circle at the origin and filled dots at (1, 0) "
       "and (-1, 0). A solid accent curve comes into the origin from upper left and lower right after passing around "
       "the outside of the dots; a dashed accent curve leaves the origin to both sides and spirals into the two "
       "dots. Short muted dashed lines through the origin touch the two accent curves there. A few black curves "
       "spiral into the dots.")
H_IN = 2.3


@figure("n4-lzn-stable-manifold", size=(FULL * 0.7, H_IN), alt=ALT)
def stable_manifold(c):
    frame(c, *BOX)
    for v in (VS, VU):
        seg = [tuple(s * 0.6 * v) for s in np.linspace(-1, 1, 51)]
        for q in pieces(seg, BOX):
            c.path(q, color="muted", width=style.VECTOR, dash="dashed")
    for o in ORB:
        draw_orbit(c, o, BOX, at=0.15, width=style.VECTOR)
    for s in STAB:
        draw_orbit(c, s, BOX, at=0.7, color="accent", width=style.CTRL)
    for u in UNST:
        draw_orbit(c, u, BOX, at=0.12, color="accent", width=style.CTRL, dash="dashed")
    c.point((0.0, 0.0), hollow=True, r=2.0)
    c.point((1.0, 0.0), r=2.0)
    c.point((-1.0, 0.0), r=2.0)
    c.label((BOX[1], 0), "x", pos="above left", color="muted", size="footnotesize")
    c.label((0, BOX[3]), "y", pos="below right", color="muted", size="footnotesize")
