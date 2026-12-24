"""N20, Chapter 7, fig:isop-rearrangement. A function with two peaks and its symmetric decreasing rearrangement.

u(x, y) = 0.9 exp(-((x - 1)^2 + y^2) / 0.45) + 0.6 exp(-((x + 1)^2 + y^2) / 0.6). For fixed x it falls with |y|, so {u > t} lies between
two graphs, which are found by bisection. The radius of {u* > t} comes from the area. The program checks one area by counting points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

LEVELS = (0.15, 0.4, 0.7)


def u(x, y):
    return 0.9 * np.exp(-((x - 1) ** 2 + y ** 2) / 0.45) + 0.6 * np.exp(-((x + 1) ** 2 + y ** 2) / 0.6)


def height(x, t):
    lo, hi = np.zeros_like(x), np.full_like(x, 3.0)
    for _ in range(60):
        m = (lo + hi) / 2
        up = u(x, m) > t
        lo, hi = np.where(up, m, lo), np.where(up, hi, m)
    return np.where(u(x, 0 * x) > t, lo, 0)


X = np.linspace(-3.5, 3.5, 70001)


def radius(t):
    return math.sqrt(2 * height(X, t).sum() * (X[1] - X[0]) / math.pi)


def parts(t, n=81):
    """The components of {u > t} as closed curves."""
    inside = u(X, 0 * X) > t
    k = np.nonzero(inside[1:] != inside[:-1])[0]
    out = []
    for i, j in zip(k[::2], k[1::2]):
        a, b = X[i + 1], X[j]
        x = (a + b) / 2 - (b - a) / 2 * np.cos(np.linspace(0, math.pi, n))
        y = height(x, t)
        out.append(np.vstack([np.stack([x, y], axis=1), np.stack([x, -y], axis=1)[::-1]]))
    return out


h = 0.005
g = np.arange(-3 + h / 2, 3, h)
xx, yy = np.meshgrid(g, g)
for t in LEVELS:
    assert abs((u(xx, yy) > t).sum() * h * h - math.pi * radius(t) ** 2) < 2e-2
assert [len(parts(t)) for t in LEVELS] == [1, 2, 1]
TOP = u(X, 0 * X).max()
S = np.linspace(0.02, TOP, 60)
R = np.array([radius(t) for t in S])
assert (np.diff(R) < 0).all()
ALT = ("In (a) three superlevel sets of a function with two peaks. The largest is one region around both peaks, the middle one has two "
       "parts, and the smallest lies around the right peak. In (b) three discs with a common center. In (c) two curves over one "
       "axis: the solid one has a low peak on the left and a high peak on the right, and the dashed one has a single peak in the "
       "middle.")


@figure("n20-isop-rearrangement", size=(FULL * 0.95, 1.9), panels=3, share=False, ratios=(1.15, 1, 1.25), alt=ALT)
def draw(a, b, c):
    for t, k in zip(LEVELS, (0.88, 0.7, 0.45)):
        for p in parts(t):
            a.path(p, closed=True, color="accent", width=0.8, fill=tint("accent", k), layer=1)
        s = np.linspace(0, 2 * math.pi, 121)[:-1]
        b.path(radius(t) * np.stack([np.cos(s), np.sin(s)], axis=1), closed=True, color="accent", width=0.8, fill=tint("accent", k), layer=1)
    for ax, w in ((a, 2.25), (b, 1.85)):
        ax.segment((-w, 0), (w, 0), color="muted", width=0.5, dash="dashed")
    c.aspect = "auto"
    c.axes(-2.6, 2.6, 0, 1, yticks=list(LEVELS), xticks=(), origin=(-2.6, 0), over=0.06)
    x = np.linspace(-2.6, 2.6, 201)
    c.path(np.stack([x, u(x, 0 * x)], axis=1), color="accent", width=1.2)
    c.path(np.vstack([np.stack([-R, S], axis=1), np.stack([R, S], axis=1)[::-1]]), color="ink", width=1.0, dash="dashed")
    c.label((1.45, 0.62), "u", pos="right", gap=2)
    c.label((-0.2, 0.84), "u^*", pos="left", gap=2)
