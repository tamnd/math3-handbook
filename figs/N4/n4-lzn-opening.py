"""N4, Chapter 9, fig:lzn-opening. The damped pendulum and its two linearizations.

x1' = x2, x2' = -sin x1 - x2/2. Left: the orbits in the window [-4.4, 4.4] x [-2.6, 2.6], with the stable manifolds
of the saddles (+-pi, 0) in the accent colour (computed backward from a short step along the stable eigenvector) and
their unstable manifolds dashed. Middle: the linearization at (0, 0), A0 = [[0, 1], [-1, -1/2]], a stable focus.
Right: the linearization at (pi, 0), A1 = [[0, 1], [1, -1/2]], a saddle, with its eigenlines. The program checks the
eigenvalues and that the unstable manifold of (pi, 0) ends at the rest point (0, 0) on one side and (2 pi, 0) on the
other.
"""

import math

import numpy as np
from n4kit import draw_orbit, eigenlines, frame, portrait, rk4

from mhb.figlib import FULL, figure, style

B = 0.5
BOX = (-4.4, 4.4, -2.6, 2.6)
LBOX = (-1.0, 1.0, -1.0, 1.0)
A0 = np.array([[0.0, 1.0], [-1.0, -B]])
A1 = np.array([[0.0, 1.0], [1.0, -B]])
W0 = np.linalg.eigvals(A0)
W1 = np.sort(np.linalg.eigvals(A1).real)
assert np.allclose(W0.real, -0.25) and abs(abs(W0[0].imag) - math.sqrt(15) / 4) < 1e-12
assert np.allclose(W1, [(-1 - math.sqrt(17)) / 4, (-1 + math.sqrt(17)) / 4])


def field(t, x):
    return [x[1], -math.sin(x[0]) - B * x[1]]


def back(t, x):
    return [-x[1], math.sin(x[0]) + B * x[1]]


def eig(lam):
    v = np.array([1.0, lam])
    return v / np.linalg.norm(v)


VS, VU = eig(W1[0]), eig(W1[1])
UNST = [rk4(field, np.array([math.pi, 0.0]) + s * 1e-4 * VU, 0.0, 40.0, 4000)[1] for s in (1, -1)]
ends = sorted(round(float(u[-1][0]) / math.pi) for u in UNST)
assert ends == [0, 2], ends
assert all(abs(u[-1][1]) < 1e-2 for u in UNST)
STAB = []
for x0 in (-math.pi, math.pi):
    for s in (1, -1):
        STAB.append(rk4(back, np.array([x0, 0.0]) + s * 1e-4 * VS, 0.0, 12.0, 2400)[1])
UNST_ALL = UNST + [rk4(field, np.array([-math.pi, 0.0]) + s * 1e-4 * VU, 0.0, 40.0, 4000)[1] for s in (1, -1)]
STARTS = [(-4.4, 2.0), (-4.4, 1.2), (4.4, -2.0), (4.4, -1.2), (-1.2, 2.6), (1.2, -2.6), (-0.5, 0.0)]
ORBITS = [rk4(field, np.array(p), 0.0, 30.0, 3000)[1] for p in STARTS]

ALT = ("Three panels. Left, a wide picture of the plane of x1 and x2: most curves spiral into the point (0, 0), and "
       "a few near the left and right edges leave the picture. Through the points (minus pi, 0) and (pi, 0), drawn "
       "as open circles, run accent curves that come in from the upper left and lower right, and dashed accent "
       "curves that leave: one branch of each spirals into (0, 0), the other runs out of the picture. Middle, a "
       "small square with curves that spiral into its centre. Right, a small square with two straight accent lines "
       "through the centre and hyperbola-like curves between them.")
H_IN = 2.0


@figure("n4-lzn-opening", size=(FULL, H_IN), panels=3, ratios=(2.2, 1.0, 1.0), share=False, alt=ALT)
def opening(a, b, c):
    frame(a, *BOX)
    for o in ORBITS:
        draw_orbit(a, o, BOX, at=0.2, width=style.VECTOR)
    for s in STAB:
        draw_orbit(a, s[::-1], BOX, at=0.5, color="accent", width=style.CTRL)
    for u in UNST_ALL:
        draw_orbit(a, u, BOX, at=0.15, color="accent", width=style.CTRL, dash="dashed")
    for x0 in (-math.pi, math.pi):
        a.point((x0, 0.0), hollow=True, r=2.0)
    a.point((0.0, 0.0), r=2.0)
    a.label((-math.pi, 0.0), r"-\pi", pos=80, color="muted", size="footnotesize", halo=True, gap=3)
    a.label((math.pi, 0.0), r"\pi", pos=80, color="muted", size="footnotesize", halo=True, gap=3)
    a.caption = "the damped pendulum"
    frame(b, *LBOX)
    portrait(b, A0, LBOX, starts=[(1.0, 0.6), (-1.0, -0.6), (0.2, 1.0), (-0.2, -1.0)], t1=14.0, n=700, at=0.15)
    b.point((0.0, 0.0), r=2.0)
    b.caption = r"linearization at $(0, 0)$"
    frame(c, *LBOX)
    eigenlines(c, A1, LBOX)
    portrait(c, A1, LBOX, t1=8.0, n=400, at=0.4)
    c.point((0.0, 0.0), hollow=True, r=2.0)
    c.caption = r"linearization at $(\pi, 0)$"
