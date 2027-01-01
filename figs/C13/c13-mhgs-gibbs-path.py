"""C13, Chapter 7, fig:mhgs-gibbs-path. The systematic scan Gibbs sampler for the standard bivariate normal law with
correlation rho = 0.9 and rho = 0.99, from (-2.5, -2.5), over 50 sweeps, with numpy's generator and the seed 74.
Each sweep draws x from N(rho y, 1 - rho^2) and then y from N(rho x, 1 - rho^2), so the path is a staircase of
horizontal and vertical segments. The closed curves are the ellipses x^2 - 2 rho x y + y^2 = (1 - rho^2) R^2 that hold
50, 90 and 99 percent of the mass, with R^2 = -2 log(1 - p). Checked: the ellipses hold the stated masses by a Monte
Carlo test with 2 * 10^5 exact draws, to 0.005; a run of 10^5 sweeps of the same sampler gives E x^2 and E x y within
four standard errors of 1 and rho; every segment of the path is horizontal or vertical; the path stays inside the axes."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

RHOS = (0.9, 0.99)
LEVELS = (0.5, 0.9, 0.99)
SWEEPS = 50
START = (-2.5, -2.5)


def gibbs(rho, n, rng):
    """The staircase of n sweeps: the points after each half step."""
    s = math.sqrt(1 - rho * rho)
    x, y = START
    pts = [(x, y)]
    for _ in range(n):
        x = rho * y + s * rng.standard_normal()
        pts.append((x, y))
        y = rho * x + s * rng.standard_normal()
        pts.append((x, y))
    return np.array(pts)


def ellipse(rho, p, n=400):
    r = math.sqrt(-2 * math.log(1 - p))
    t = np.linspace(0, 2 * math.pi, n)
    return np.c_[r * np.cos(t), r * (rho * np.cos(t) + math.sqrt(1 - rho * rho) * np.sin(t))]


CHECK = np.random.default_rng(7)
for rho in RHOS:
    z1, z2 = CHECK.standard_normal(200000), CHECK.standard_normal(200000)
    xs, ys = z1, rho * z1 + math.sqrt(1 - rho * rho) * z2
    q = (xs * xs - 2 * rho * xs * ys + ys * ys) / (1 - rho * rho)
    for p in LEVELS:
        assert abs(np.mean(q <= -2 * math.log(1 - p)) - p) < 0.005
    long_run = gibbs(rho, 100000, np.random.default_rng(8))[2::2]
    # x_k is AR(1) with the coefficient rho^2, so x_k^2 has the asymptotic variance 2 (1 + rho^4) / (1 - rho^4).
    tol = 4 * math.sqrt(2 * (1 + rho ** 4) / (1 - rho ** 4) / 100000)
    assert abs(np.mean(long_run[:, 0] ** 2) - 1) < tol
    assert abs(np.mean(long_run[:, 0] * long_run[:, 1]) - rho) < tol

RNG = np.random.default_rng(74)
PATHS = [gibbs(rho, SWEEPS, RNG) for rho in RHOS]
L = 3.5
for path in PATHS:
    d = np.diff(path, axis=0)
    assert np.all((d[:, 0] == 0) | (d[:, 1] == 0))
    assert np.all(np.abs(path) < L)
FINAL = [path[-1] for path in PATHS]

ALT = ("Two square panels with three nested ellipses along the diagonal y = x, thin for the right panel. Each shows a "
       "staircase path of horizontal and vertical steps that starts at (-2.5, -2.5). Left, rho = 0.9: the steps are "
       f"of moderate length and the path reaches the centre and beyond, ending near ({FINAL[0][0]:.1f}, "
       f"{FINAL[0][1]:.1f}). Right, rho = 0.99: the steps are tiny and the path creeps along the diagonal, ending near "
       f"({FINAL[1][0]:.1f}, {FINAL[1][1]:.1f}).")


@figure("c13-mhgs-gibbs-path", size=(FULL, 3.0), panels=2, aspect="equal", share=False, alt=ALT)
def draw(a, b):
    for cv, rho, path in zip((a, b), RHOS, PATHS):
        cv.axes(-L, L, -L, L, xlabel="x", ylabel="y", xticks=[-3, 0, 3], yticks=[-3, 0, 3], origin=(-L, -L),
                over=0.2)
        for p in LEVELS:
            cv.path(ellipse(rho, p), color="muted", width=style.CTRL, closed=True)
        cv.polyline(path, color="series1", width=style.CTRL)
        cv.point(START, r=1.4)
        cv.label((-3.3, 3.0), rf"\rho = {rho:g}", pos="right")
