"""P8, Chapter 8, fig:gcp-sudakov. Separated points in an ellipse and the lower bound of Sudakov.

The ellipse has the half axes 1 and 1/2, so the supremum of <g, t> over it is sqrt(g_1^2 + g_2^2 / 4), with the mean
0.966 (an integral over the angle). For each e the program looks for many points with distances of at least e in a fixed
list of random points of the ellipse and of its boundary, and computes e / sqrt(2) times the mean of the maximum of so
many independent variables. It checks the distances and that the bound stays below the mean.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 20001)[:-1]
MEAN = math.sqrt(math.pi / 2) * float(np.mean(np.sqrt(np.cos(T) ** 2 + np.sin(T) ** 2 / 4)))
assert math.isclose(MEAN, 0.966, abs_tol=5e-4)
X = np.linspace(0, 10, 4001)
PHI = np.array([0.5 * math.erfc(-x / math.sqrt(2)) for x in X])


def mean_max(n):
    y = 1 - PHI**n - (1 - PHI) ** n
    return float(np.sum(y) - y[0] / 2) * float(X[1] - X[0])


assert math.isclose(mean_max(2), 1 / math.sqrt(math.pi), rel_tol=1e-4)
rng = np.random.default_rng(5)
RIM = np.stack([np.cos(T[::50]), np.sin(T[::50]) / 2], axis=1)
Q = rng.uniform(-1, 1, (4000, 2)) * (1, 0.5)
Q = np.concatenate([RIM, Q[Q[:, 0] ** 2 + 4 * Q[:, 1] ** 2 <= 1]])


def separated(e):
    best = []
    for start in range(0, 400, 40):
        left, out = np.roll(Q, -start, axis=0) if start else Q, []
        p = left[0]
        while True:
            out.append(p)
            left = left[np.linalg.norm(left - p, axis=1) >= e]
            if not len(left):
                break
            p = left[np.argmin(np.linalg.norm(left - p, axis=1))]
        if len(out) > len(best):
            best = out
    return np.array(best)


EPS = [round(0.1 + 0.05 * k, 2) for k in range(39)]
BOUND = []
for e in EPS:
    pts = separated(e)
    d = np.linalg.norm(pts[:, None] - pts[None], axis=2) + 9 * np.eye(len(pts))
    assert d.min() >= e - 1e-12
    BOUND.append((e, e / math.sqrt(2) * mean_max(len(pts))))
    if e == 0.4:
        SHOW = pts
assert len(SHOW) == 13
assert max(v for _, v in BOUND) < MEAN

ALT = ("(a) An ellipse with 13 points in it and on it, and thin circles of radius 0.2 around them that do not overlap. "
       "(b) Dots over e from 0.1 to 2. They rise from about 0.2 at the left to about 0.8 at the right, with jumps "
       "down, the largest near 1.15, and stay below a dashed line at 0.966.")


@figure("p8-gcp-sudakov", size=(0.95 * FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def sudakov(a, b):
    a.view(-1.25, 1.25, -0.84, 0.84)
    a.curve([(float(x), float(y)) for x, y in RIM] + [tuple(map(float, RIM[0]))], color="accent", width=1.1)
    for p in SHOW:
        a.curve([(float(p[0] + 0.2 * math.cos(t)), float(p[1] + 0.2 * math.sin(t)))
                 for t in np.linspace(0, 2 * math.pi, 41)], color="muted", width=0.4)
        a.point(tuple(map(float, p)), color="ink", r=1.6)
    a.caption = r"$\varepsilon = 0.4$"
    b.axes(0, 2.1, 0, 1.1, xlabel=r"\varepsilon", ylabel="", xticks=[0.5, 1, 1.5, 2], yticks=[0.5, 1], over=0.04)
    b.segment((0, MEAN), (2.1, MEAN), color="ink", width=0.8, dash="dashed")
    for e, v in BOUND:
        b.point((e, v), color="accent", r=1.5)
    b.caption = "lower bound"
