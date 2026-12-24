"""N20, Chapter 12, fig:scon-variation. A normal change of a catenoid, and the second order part of the change of area for two bumps.

For a function phi of the parameter s only, Q(phi) = 2 pi times the integral of phi'^2 - 2 phi^2 / cosh(s)^2. The program checks this
against second differences of the true area of the moved surface, for the bumps cos(pi s / 2L)^2 with L = 0.6 and L = 3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 20000


def bump(s, w):
    return np.where(np.abs(s) < w, np.cos(np.pi * s / (2 * w)) ** 2, 0)


def moved(s, w, t):
    """The profile (distance from the axis, height) moved by t times the bump along the normal."""
    f = t * bump(s, w)
    return np.cosh(s) + f / np.cosh(s), s - f * np.tanh(s)


def area(w, t):
    s = np.linspace(-w, w, N + 1)
    u, v = moved(s, w, t)
    return math.pi * float(np.sum((u[1:] + u[:-1]) * np.hypot(np.diff(u), np.diff(v))))


def second(w):
    s = -w + (np.arange(N) + 0.5) * 2 * w / N
    d = np.pi / (2 * w) * np.sin(np.pi * s / w)
    return 2 * math.pi * float(np.sum(d ** 2 - 2 * bump(s, w) ** 2 / np.cosh(s) ** 2)) * 2 * w / N


Q = {}
for w in (0.6, 3.0):
    h = 0.02
    slope = (area(w, h) - area(w, -h)) / (2 * h)
    curv = (area(w, h) - 2 * area(w, 0) + area(w, -h)) / h ** 2
    Q[w] = second(w)
    assert abs(slope) < 1e-2 and abs(curv - Q[w]) < 2e-2 * abs(Q[w])
assert Q[0.6] > 0 > Q[3.0]
ALT = ("Two panels. (a) The two branches of the profile of a catenoid on both sides of its axis, and a dashed curve near each branch "
       "that is moved along the normal in the middle part and agrees with it near the ends. (b) Two parabolas with the vertex at the "
       "origin. The one for the narrow bump opens upward and the one for the wide bump opens downward.")


@figure("n20-scon-variation", size=(FULL * 0.95, 2.3), panels=2, share=False, ratios=(1.35, 1), alt=ALT)
def draw(a, b):
    s = np.linspace(-1.5, 1.5, 121)
    u, v = np.cosh(s), s
    mu, mv = moved(s, 1.2, 0.35)
    a.segment((0, -1.6), (0, 1.6), color="muted", width=0.5, dash="dashed")
    for sign in (1, -1):
        a.path(np.stack([sign * u, v], axis=1), color="accent", width=1.4)
        a.path(np.stack([sign * mu, mv], axis=1), color="series2", width=1.1, dash="dashed")
    for q in (-0.6, 0.0, 0.6):
        x, y = np.cosh(q), q
        p = moved(np.array([q]), 1.2, 0.35)
        a.arrow((x, y), (float(p[0][0]), float(p[1][0])), color="ink", width=0.7)
    a.label((-1.0, 0), "M", pos="right", color="accent", gap=4)
    a.label((1.38, 0.0), r"F_t(M)", pos="right", color="series2", gap=4)
    a.label((0, 1.6), r"\text{axis}", pos="right", color="muted", gap=3)
    a.caption = "a normal change"
    b.aspect = "auto"
    b.axes(-1, 1, -6, 10, xlabel="t", ylabel=r"\tfrac{t^2}{2} Q(\varphi)", xticks=(), yticks=(), over=0.12, zero="")
    t = np.linspace(-1, 1, 81)
    for w, color in ((0.6, "series1"), (3.0, "series2")):
        k = min(1.0, math.sqrt(9.5 / abs(Q[w] / 2)))
        b.path(np.stack([k * t, (k * t) ** 2 * Q[w] / 2], axis=1), color=color, width=1.4)
    b.text((0.62, Q[0.6] / 2 * 0.62 ** 2), "narrow", pos="right", color="series1", gap=5)
    b.text((0.62, Q[3.0] / 2 * 0.62 ** 2), "wide", pos="below left", color="series2", gap=4)
    b.caption = "the change of area"
