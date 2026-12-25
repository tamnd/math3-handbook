"""G5, Chapter 12, fig:lef-rp2. A map of the projective plane with exactly one fixed point.

The point (x, y) of the unit disc stands for the line through (x, y, sqrt(1 - x^2 - y^2)); opposite points of the
boundary circle are the same line. The matrix M = [[cos th, -sin th, 0], [sin th, cos th, 0], [0, 0, 2]] with
th = pi/6 sends the line through p to the line through M p, so (x, y) goes to R(x, y) / sqrt(r^2 + 4 (1 - r^2)),
where R is the rotation by th and r = |(x, y)|. The arrows go from points on the circles r = 0.35, 0.65 and 0.92 to
their images. The program checks the formula against M directly, that M has e_3 as its only real eigenvector, that
r strictly decreases off the centre and the boundary, and that on the boundary the map is the rotation by th.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TH = math.pi / 6
M = np.array([[math.cos(TH), -math.sin(TH), 0], [math.sin(TH), math.cos(TH), 0], [0, 0, 2.0]])
ev = np.linalg.eigvals(M)
real = [l for l in ev if abs(l.imag) < 1e-12]
assert len(real) == 1 and abs(real[0] - 2) < 1e-12
R = M[:2, :2]


def F(p):
    p = np.asarray(p, float)
    r2 = p @ p
    return R @ p / math.sqrt(r2 + 4 * (1 - r2))


rng = np.random.default_rng(5)
for _ in range(500):
    p = rng.uniform(-0.7, 0.7, 2)
    v = np.array([p[0], p[1], math.sqrt(1 - p @ p)])
    w = M @ v
    w = w / np.linalg.norm(w)
    assert w[2] > 0 and np.allclose(w[:2], F(p))
    assert np.linalg.norm(F(p)) < np.linalg.norm(p) or np.linalg.norm(p) < 1e-12
for s in np.linspace(0, 2 * math.pi, 50):
    p = np.array([math.cos(s), math.sin(s)])
    assert np.allclose(F(p), R @ p)

ALT = ("A disc standing for the projective plane, with opposite boundary points identified. Arrows that start on "
       "three circles inside the disc turn by thirty degrees and move inward. No arrow starts on the boundary. The "
       "centre is a dot, the one fixed point.")


@figure("g5-lef-rp2", size=(FULL * 0.55, 2.6), alt=ALT)
def plot(ax):
    ax.region([(math.cos(s), math.sin(s)) for s in np.linspace(0, 2 * math.pi, 145)[:-1]], k=0.92, edge="ink",
              width=0.8)
    for r, n in ((0.35, 6), (0.65, 9), (0.92, 12)):
        for k in range(n):
            s = 2 * math.pi * (k + 0.5 * (r > 0.5)) / n
            p = np.array([r * math.cos(s), r * math.sin(s)])
            q = F(p)
            ax.arrow(p, q, color="accent", width=0.9)
            ax.point(p, r=1.0, color="muted")
    ax.point((0, 0), r=2.2)
    ax.view(-1.12, 1.12, -1.12, 1.12)
