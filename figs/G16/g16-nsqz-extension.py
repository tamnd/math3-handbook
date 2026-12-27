"""G16, Chapter 10, fig:nsqz-extension. The extended function K over q for m = 3.5, eps = 1/5, delta = 1/2.

The program asserts that K is continuous at q = 1, that f lies on or above the line (pi + eps) q for q >= 1, and that
it joins the line at q = 1 + l.
"""

import math

import numpy as np

from mhb.figlib import figure

TOP, EPS = 3.5, 0.2
SLOPE = math.pi + EPS
ELL = 2 * (TOP / SLOPE - 1)


def step(t):
    s = np.clip(t, 1e-3, 1 - 1e-3)
    return np.where(t <= 0, 0.0, np.where(t >= 1, 1.0, 1 / (1 + np.exp(np.clip(1 / s - 1 / (1 - s), -500, 500)))))


inner = lambda q: TOP * step((q - 0.25) / 0.65)       # m - H for a function H of |z| with H = m for |z| <= 1/2
s = np.linspace(1, 1.6, 60001)
mid = (s[1:] + s[:-1]) / 2
f = TOP + SLOPE * np.concatenate([[0.0], np.cumsum(step((mid - 1) / ELL) * np.diff(s))])
assert math.isclose(float(inner(1.0)), TOP) and np.all(f >= SLOPE * s - 1e-6)
assert np.allclose(f[s >= 1 + ELL], SLOPE * s[s >= 1 + ELL], atol=1e-6)

ALT = ("Two panels. On the left a blue curve that is 0 at first, rises to the height 3.5 and is flat up to q equal to 1. "
       "There an orange curve goes on, bends up and rises as a line. A dashed line from the origin crosses the blue "
       "curve and runs below the orange one. On the right the part near q equal to 1 in a larger size. The orange curve starts "
       "flat above a thin black line and joins it at a dot. The dashed line lies below both.")


@figure("g16-nsqz-extension", size=(5.2, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    q = np.linspace(0, 1, 201)
    a.axes(0, 1.45, 0, 4.8, xlabel="q", ylabel="K", xticks=(1,), yticks=(1, 2, 3, 4), zero="0", over=0.08)
    a.path([(0, 0), (1.45, 1.45 * math.pi)], color="muted", width=0.8, dash="dashed")
    a.path(np.stack([q, inner(q)], axis=-1), color="series1", width=1.4)
    n = s <= 1.45
    a.path(np.stack([s, f], axis=-1)[n][::300], color="series2", width=1.4)
    a.view(-0.17, 1.65, -0.6, 5.7)
    lo, hi = 3.0, 3.95
    b.axes(0.95, 1.17, lo, hi, xlabel="q", ylabel="", xticks=(), yticks=(), zero="", origin=(0.95, lo), over=0.01)
    x = np.array([0.95, 1.17])
    b.path(np.stack([x, math.pi * x], axis=-1), color="muted", width=0.8, dash="dashed")
    b.path(np.stack([x, SLOPE * x], axis=-1), color="ink", width=0.6)
    b.path([(0.95, TOP), (1, TOP)], color="series1", width=1.4)
    n = s <= 1.17
    b.path(np.stack([s, f], axis=-1)[n][::100], color="series2", width=1.4)
    b.point((1 + ELL, SLOPE * (1 + ELL)), color="ink", r=2.0)
    for v, name in ((1, "1"), (1 + ELL, r"1 + \ell")):
        b.path([(v, lo - 0.015), (v, lo + 0.015)], color="ink", width=0.5)
        b.label((v, lo), name, pos="below", size="footnotesize")
    b.view(0.93, 1.19, 2.83, 4.05)
