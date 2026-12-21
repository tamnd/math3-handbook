"""N4, Chapter 9, fig:lzn-zoom. Zooming in on a saddle of the damped pendulum.

x1' = x2, x2' = -sin x1 - x2/2 near the equilibrium (pi, 0), drawn in the shifted coordinates u = x1 - pi, v = x2 in
three windows of half-width 3, 0.6 and 0.1. The accent curves are the stable and unstable manifolds of the saddle
(the unstable ones dashed), the muted dashed lines are the eigenvector lines of the linearization A = [[0, 1],
[1, -1/2]]. In the widest window the manifolds bend away from the lines; in the smallest the picture is that of
x' = A x. The program checks the Jacobian matrix, the eigenvalues and that the manifolds approach the lines.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, pieces, rk4

from mhb.figlib import FULL, figure, style

A = np.array([[0.0, 1.0], [1.0, -0.5]])
W = [3.0, 0.6, 0.1]


def f(t, z):
    """The pendulum field in the coordinates u = x1 - pi, v = x2: sin(u + pi) = -sin u."""
    u, v = z
    return [v, math.sin(u) - v / 2]


def back(t, z):
    if max(abs(z[0]), abs(z[1])) > 5:
        return [0.0, 0.0]
    return [-q for q in f(t, z)]


def fwd(t, z):
    if max(abs(z[0]), abs(z[1])) > 5:
        return [0.0, 0.0]
    return f(t, z)


h = 1e-6
J = np.array([[(f(0, (h, 0))[i] - f(0, (-h, 0))[i]) / (2 * h), (f(0, (0, h))[i] - f(0, (0, -h))[i]) / (2 * h)]
              for i in range(2)])
assert np.allclose(J, A, atol=1e-8)
w, V = np.linalg.eig(A)
w, V = w.real, V.real
assert np.allclose(sorted(w), [(-0.5 - math.sqrt(4.25)) / 2, (-0.5 + math.sqrt(4.25)) / 2])
VS, VU = V[:, np.argmin(w)], V[:, np.argmax(w)]
EPS = 1e-7
STAB = [rk4(back, s * EPS * VS, 0.0, 30.0, 6000)[1][::-1] for s in (1, -1)]
UNST = [rk4(fwd, s * EPS * VU, 0.0, 30.0, 6000)[1] for s in (1, -1)]
# Near the saddle the manifolds hug the eigenvector lines: the angle is below 0.01 rad within distance 0.1.
for br, v in ((STAB, VS), (UNST, VU)):
    for b in br:
        for p in b:
            r = math.hypot(*p)
            if 1e-4 < r < 0.1:
                assert abs(p[0] * v[1] - p[1] * v[0]) / r < 0.01, (p, v)


def starts(d, k=5):
    """Points on the edge of the window of half-width d where the field points inward."""
    out = []
    for s in np.linspace(-1, 1, k + 2)[1:-1]:
        for p, nrm in (((s * d, d), (0, -1)), ((s * d, -d), (0, 1)), ((-d, s * d), (1, 0)), ((d, s * d), (-1, 0))):
            if np.dot(f(0, p), nrm) > 1e-12:
                out.append(p)
    return out


ORB = []
for d in W:
    ORB.append([rk4(fwd, np.array(p), 0.0, 30.0, 6000)[1] for p in starts(d)])

ALT = ("Three square panels of half-widths 3, 0.6 and 0.1 around the saddle of the damped pendulum. In each, two "
       "accent curves cross at the centre, one solid with arrows towards the centre and one dashed with arrows away "
       "from it, and muted dashed straight lines run through the centre. In the left panel the accent curves bend "
       "away from the straight lines; in the right panel they lie on them, and the other curves look like "
       "hyperbolas.")
H_IN = 2.0


@figure("n4-lzn-zoom", size=(FULL, H_IN), panels=3, share=False, alt=ALT)
def zoom(a, b, c):
    for p, d, orbs in zip((a, b, c), W, ORB, strict=True):
        box = (-d, d, -d, d)
        frame(p, *box)
        for v in (VS, VU):
            seg = [tuple(s * 3 * d * v) for s in np.linspace(-1, 1, 201)]
            for q in pieces(seg, box):
                p.path(q, color="muted", width=style.VECTOR, dash="dashed")
        for o in orbs:
            draw_orbit(p, o[::3], box, at=0.3, width=style.VECTOR)
        for s in STAB:
            draw_orbit(p, s[::3], box, at=0.4, color="accent", width=style.CTRL)
        for u in UNST:
            draw_orbit(p, u[::3], box, at=0.6, color="accent", width=style.CTRL, dash="dashed")
        p.point((0.0, 0.0), hollow=True, r=2.0)
        p.caption = f"half-width ${d:g}$"
