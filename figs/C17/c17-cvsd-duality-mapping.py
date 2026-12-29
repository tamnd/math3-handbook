"""C17, Chapter 3, fig:cvsd-duality-mapping. The duality mapping of l^(3/2) on R^2 at x = (1, 4).

||x||_(3/2) = 9^(2/3) = 3^(4/3), and J(x) = ||x||^(2-p) (|x_i|^(p-1) sign x_i) = 3^(2/3) (1, 2). The supporting line
<u, J(x)> = ||x||^2 is u1 + 2 u2 = 9. The ball ||u||_(3/2) <= ||x|| is drawn through u = r (s|c|^(4/3), s|s|^(4/3)).
"""

import numpy as np

from mhb.figlib import FULL, figure

P = 1.5
X = np.array([1.0, 4.0])
R = float(np.sum(np.abs(X) ** P) ** (1 / P))
J = R ** (2 - P) * np.abs(X) ** (P - 1) * np.sign(X)
assert abs(R - 3 ** (4 / 3)) < 1e-12 and np.allclose(J, 3 ** (2 / 3) * np.array([1.0, 2.0]))
assert abs(float(X @ J) - R * R) < 1e-9 and abs(float(np.sum(J ** 3)) ** (1 / 3) - R) < 1e-9   # <x, J> = ||x||^2 = ||J||_3^2
TH = np.linspace(0, 2 * np.pi, 721)
BALL = np.stack([R * np.sign(np.cos(TH)) * np.abs(np.cos(TH)) ** (4 / 3),
                 R * np.sign(np.sin(TH)) * np.abs(np.sin(TH)) ** (4 / 3)], axis=1)
assert np.allclose(np.sum(np.abs(BALL) ** P, axis=1), R ** P)
assert np.max(BALL @ J) <= R * R + 1e-9                              # the ball lies on one side of the line
D = np.array([2.0, -1.0])                                            # the direction of the line
assert abs(float(D @ J)) < 1e-12
N = J / np.linalg.norm(J)
assert abs(float(N @ (X / np.linalg.norm(X)))) < 0.98                # J(x) is not parallel to x

ALT = ("A rounded diamond centred at the origin, the unit ball of an l^{3/2} norm scaled to pass through the point "
       "x = (1, 4) near its top. A line touches the ball at x. From x an arrow points away from the ball, normal "
       "to the line, and a dashed ray from the origin through x points in another direction.")


@figure("c17-cvsd-duality-mapping", size=(FULL, 2.9), alt=ALT)
def duality(c):
    c.view(-5.2, 6.6, -4.9, 6.6)
    c.axes(-4.8, 5.4, -4.6, 5.6, xlabel="u_1", ylabel="u_2", xticks=[-2, 2], yticks=[-2, 2], over=0.3)
    c.region([tuple(p) for p in BALL], color="accent", k=0.88)
    c.curve([tuple(p) for p in BALL], color="accent")
    c.segment(tuple(X - 1.9 * D), tuple(X + 2.2 * D), color="ink", width=0.8)
    c.path([(0, 0), tuple(1.38 * X)], color="muted", dash="dashed", width=0.8)
    c.arrow(tuple(X), tuple(X + 1.7 * N), color="ink", width=1.2, label=r"J(x)", pos="right")
    c.point(tuple(X), r=1.7)
    c.label((1.0, 4.75), r"x", pos="above")
    c.label(tuple(X + 2.0 * D), r"u_1 + 2 u_2 = 9", pos="above right")
