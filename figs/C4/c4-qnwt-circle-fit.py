"""C4, Chapter 8, fig:qnwt-circle-fit. The Gauss-Newton method fits a circle to 14 noisy points.

The points are p_i = (1, 2) + rho_i (cos t_i, sin t_i), with 14 angles t_i drawn uniformly from [0.3, 4.4] and the
radii rho_i = 3 + noise of standard deviation 0.15 (numpy default_rng(8)). The residuals are r_i = |p_i - c| - R.
Gauss-Newton from (c_1, c_2, R) = (0, 0, 1) gives f = 88.43, 1.514, 0.09918, 0.074992, ... and reaches the fit
c = (1.03390, 1.98690), R = 3.00374 with f = 0.0749921 and |J^T r| < 1e-12 after 7 steps. The residual is small but
not zero, and the errors |x_k - x^*| fall by a factor of about 0.003 per step from k = 3 on: fast linear
convergence, as thm:qnwt-gauss-newton predicts. At x^* the largest |r_i| is 0.226, the smallest eigenvalue of
J^T J is s^2 = 1.604, the dropped term S = sum r_i Hess r_i has |S|/s^2 = 0.0119, and the matrix (J^T J)^{-1} S has
the spectral radius 0.00308, the observed factor. The figure draws the points, the starting circle, the circle after
one step and the fitted circle with its center. The program runs the method and checks these numbers."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

RNG = np.random.default_rng(8)
N = 14
TH = np.sort(RNG.uniform(0.3, 4.4, N))
RAD = 3 + RNG.normal(0, 0.15, N)
P = np.stack([1 + RAD * np.cos(TH), 2 + RAD * np.sin(TH)], 1)


def residual(x):
    return np.hypot(P[:, 0] - x[0], P[:, 1] - x[1]) - x[2]


def jacobian(x):
    d = np.hypot(P[:, 0] - x[0], P[:, 1] - x[1])
    return np.stack([-(P[:, 0] - x[0]) / d, -(P[:, 1] - x[1]) / d, -np.ones(N)], 1)


def half(x):
    r = residual(x)
    return float(r @ r) / 2


XS = [np.array([0.0, 0.0, 1.0])]
for _ in range(10):
    x = XS[-1]
    XS.append(x + np.linalg.lstsq(jacobian(x), -residual(x), rcond=None)[0])
XF = XS[-1]
ERR = [float(np.linalg.norm(x - XF)) for x in XS]
assert np.linalg.norm(jacobian(XS[7]).T @ residual(XS[7])) < 1e-12
assert np.allclose(XF, [1.03389787, 1.98689956, 3.00374141], atol=1e-8)
assert abs(half(XF) - 0.07499208437) < 1e-11
assert abs(half(XS[1]) - 1.5136) < 1e-4 and abs(half(XS[2]) - 0.09918) < 1e-5
assert all(0.0015 < ERR[k + 1] / ERR[k] < 0.0035 for k in range(3, 7))
RF, JF = residual(XF), jacobian(XF)
S = np.zeros((3, 3))  # the dropped term sum r_i Hess r_i of eq:qnwt-ls-hessian at x^*
for i in range(N):
    u = P[i] - XF[:2]
    d = float(np.linalg.norm(u))
    S[:2, :2] += RF[i] * (np.eye(2) - np.outer(u, u) / d**2) / d
S2 = float(np.linalg.eigvalsh(JF.T @ JF)[0])
assert abs(float(np.max(np.abs(RF))) - 0.226) < 1e-3 and abs(S2 - 1.604) < 1e-3
assert abs(np.linalg.norm(S, 2) / S2 - 0.0119) < 1e-4
assert abs(max(abs(np.linalg.eigvals(np.linalg.solve(JF.T @ JF, S)))) - 0.00308) < 1e-5

ALT = ("Fourteen dots lie near an arc of a circle, from the right side over the top to the lower left. A small dashed "
       "circle of radius 1 around the origin is the start. A dotted circle, the result of one Gauss-Newton step, "
       "passes near the dots. A solid circle of radius about 3 around a marked center near (1, 2) passes through "
       "the middle of the dots: the fitted circle.")


def circ(c, x, **kw):
    c.circle((float(x[0]), float(x[1])), float(x[2]), **kw)


@figure("c4-qnwt-circle-fit", size=(WIDE, 3.6), alt=ALT)
def circle_fit(c):
    c.view(-3.6, 5.2, -1.7, 5.7)
    c.axes(-3.2, 4.8, -1.4, 5.5, xticks=[-2, 2, 4], yticks=[2, 5], zero="")
    circ(c, XS[0], color="muted", width=0.8, dash="dashed")
    circ(c, XS[1], color="muted", width=0.8, dash="dotted")
    circ(c, XF, color="accent", width=1.1)
    c.point((float(XF[0]), float(XF[1])), color="accent", r=1.4)
    for p in P:
        c.point((float(p[0]), float(p[1])), color="ink", r=1.3)
    c.label((float(XF[0]), float(XF[1])), r"c", pos="below right", color="accent")
    c.label((0.7, 0.7), r"x_0", pos="above right", color="muted")
    t = 4.9
    c.label((float(XS[1][0] + XS[1][2] * math.cos(t)), float(XS[1][1] + XS[1][2] * math.sin(t))), r"x_1",
            pos="below right", color="muted")
    c.label((float(XF[0] + XF[2] * math.cos(-0.3)), float(XF[1] + XF[2] * math.sin(-0.3))), r"x^*",
            pos="right", color="accent")
