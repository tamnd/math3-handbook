"""G16, Chapter 2, fig:darb-tubular. The tubular neighborhood of a curve in the plane.

(a) The bundle N(eps) over a piece of the curve, with the arc length to the right and the normal coordinate up. (b) The
image under E(s, v) = c(s) + v n(s). The program asserts that n is a unit normal, that the determinant 1 - v k(s) of E
is positive on the strip, and that E is one to one on a grid of points.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EPS = 0.42
T = np.linspace(-0.2, 1.2, 4001) * 2 * math.pi


def c(t):
    return np.array([0.62 * t, 0.62 * np.sin(t)]).T


v = 0.62 * np.array([1 + 0 * T, np.cos(T)]).T
speed = np.hypot(v[:, 0], v[:, 1])
S = np.concatenate([[0], np.cumsum((speed[1:] + speed[:-1]) / 2 * np.diff(T))])
n = np.array([-v[:, 1], v[:, 0]]).T / speed[:, None]
k = 0.62 * 0.62 * (-np.sin(T)) / speed ** 3
assert np.allclose(np.sum(n * v, axis=1), 0, atol=1e-12) and np.min(1 - EPS * abs(k)) > 0.2
idx = np.linspace(0, len(T) - 1, 17).astype(int)


def E(i, u):
    return c(T[i]) + np.asarray(u)[..., None] * n[i] if np.ndim(i) == 0 else c(T[i]) + u * n[i]


sample = np.concatenate([E(np.arange(0, 4001, 40), u) for u in np.linspace(-EPS, EPS, 9)])
gap = np.linalg.norm(sample[:, None] - sample[None], axis=2) + 9 * np.eye(len(sample))
assert np.min(gap) > 0.01

ALT = ("Two panels with an arrow between them. Left, a straight horizontal strip with a middle line marked 0 and short "
       "vertical segments. Right, a wavy band around a curve marked Q, with short straight segments that cross the "
       "curve at right angles.")


@figure("g16-darb-tubular", size=(5.3, 1.9), panels=2, share=True, ratios=(1.12, 1), alt=ALT)
def tube(a, b):
    L = float(S[-1])
    a.region([(0, -EPS), (L, -EPS), (L, EPS), (0, EPS)], color="series3", k=0.85)
    for u in (-EPS, EPS):
        a.segment((0, u), (L, u), color="series3", width=0.8, dash="dashed")
    band = np.concatenate([E(np.arange(0, 4001, 40), -EPS), E(np.arange(4000, -1, -40), EPS)])
    b.region(band, color="series3", k=0.85)
    for u in (-EPS, EPS):
        b.path(E(np.arange(0, 4001, 40), u), color="series3", width=0.8, dash="dashed")
    for i in idx:
        s = float(S[i])
        a.segment((s, -EPS), (s, EPS), color="series2", width=0.8)
        b.segment(E(i, -EPS), E(i, EPS), color="series2", width=0.8)
    a.segment((0, 0), (L, 0), color="series1", width=1.4)
    b.curve(c(T[::40]), color="series1", width=1.4)
    a.label((0, 0), "0", pos="left", color="series1")
    b.label(c(T[-1]), "Q", pos="right", color="series1")
    a.brace((L, EPS), (L, 0), label=r"\varepsilon")
    a.caption = r"the bundle $N(\varepsilon)$"
    b.caption = r"its image under $E$"
