"""G16, Chapter 11, fig:hofr-levels. The function f of the proof of the dense orbits, and a band of levels of F.

f is m h((t - alpha')/w) h((beta' - t)/w) with the smooth step h, so its support is [alpha', beta'], a compact subset
of (alpha, beta), and it is m on an open interval. F = q^2/4 + p^2 - 1 has no critical point near S = {F = 0}. The
program asserts these facts and that the four drawn levels lie in the support of H = f o F.
"""

import math

import numpy as np

from mhb.figlib import figure


def step(t):
    s = np.clip(t, 1e-3, 1 - 1e-3)
    return np.where(t <= 0, 0.0, np.where(t >= 1, 1.0, 1 / (1 + np.exp(np.clip(1 / s - 1 / (1 - s), -500, 500)))))


ALPHA, BETA, LO, HI, W, M = -0.5, 0.5, -0.45, 0.45, 0.25, 1.0
f = lambda t: M * step((t - LO) / W) * step((HI - t) / W)
t = np.linspace(-0.7, 0.7, 1401)
v = f(t)
assert ALPHA < LO < LO + W < HI - W < HI < BETA
assert np.all(v[(t <= LO) | (t >= HI)] == 0) and np.all(v[(t > LO) & (t < HI)] > 0)
assert np.allclose(v[(t >= LO + W) & (t <= HI - W)], M) and v.max() <= M
LEVELS = (-0.4, -0.2, 0.2, 0.4)
assert all(f(np.array(x)) > 0 for x in LEVELS)
th = np.linspace(0, 2 * math.pi, 361)
level = lambda c: np.stack([2 * math.sqrt(1 + c) * np.cos(th), math.sqrt(1 + c) * np.sin(th)], axis=-1)
for c in LEVELS + (0.0,):
    z = level(c)
    assert np.allclose(z[:, 0] ** 2 / 4 + z[:, 1] ** 2 - 1, c)
    assert np.all(np.hypot(z[:, 0] / 2, 2 * z[:, 1]) > 0)          # the gradient (q/2, 2p) is not 0 there

ALT = ("Two panels. In the first, an orange curve on a horizontal axis with the marks alpha and beta: it is 0, rises "
       "smoothly to a flat top at the height m, which a dashed line marks, and falls back to 0 before beta. In the "
       "second, a gray elliptic ring around the origin. In the ring lie the solid orange ellipse S and four thin blue "
       "ellipses, two inside S and two outside it.")


@figure("g16-hofr-levels", size=(5.0, 2.3), panels=2, share=False, alt=ALT)
def draw(a, b):
    a.aspect = "auto"
    a.axes(-0.75, 0.75, 0, 1.25, xlabel="t", ylabel="f(t)", xticks=(ALPHA, BETA), yticks=(),
           xticklabels=("\\alpha", "\\beta"), zero="", origin=(-0.75, 0), over=0.12)
    a.path([(-0.75, M), (0.75, M)], color="muted", width=0.8, dash="dashed")
    a.label((-0.75, M), "m", pos="left", size="footnotesize")
    a.path(np.stack([t, v], axis=-1), color="series2", width=1.4)
    a.view(-0.95, 1.0, -0.2, 1.5)
    outer, inner = level(HI), level(LO)
    b.region(np.concatenate([outer, inner[::-1]]), color="muted", k=0.8)
    for c in LEVELS:
        b.path(level(c), color="series1", width=0.8)
    b.path(level(0.0), color="series2", width=1.3)
    b.view(-2.7, 2.7, -1.35, 1.35)
