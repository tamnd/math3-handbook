"""G10, Chapter 2, fig:fibr-lifting. A homotopy of paths in B and its lift to E.

A point (u, v, h) of the picture is drawn at (u + 0.5 v, 0.32 v + h), an oblique view. The base B is the
parallelogram 0 <= u <= 4, 0 <= v <= 2 at the height h = 0, and E is the same parallelogram at the height 2.6. The
map p is the vertical projection (u, v, h) -> (u, v, 0). The homotopy is g_t(s) = (0.5 + 3 s, 0.5 + t +
0.2 sin(pi s)(1 - t)), drawn for t = 0, 1/4, 1/2, 3/4, 1. Its lift is g~_t(s) = (g_t(s), 2.6 + 0.12 sin(2 pi s +
t)): a point over g_t(s), so p g~_t = g_t. The lift g~_0 is drawn thick. Grey dashed lines join three points of
g~_0 to the points of g_0 below them. The program checks that p g~_t = g_t, that g~ at t = 0 is g~_0, that all
curves stay inside their parallelograms, and that in the picture each lift stays inside the drawn sheet E.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

S = np.linspace(0, 1, 121)
TS = [0, 0.25, 0.5, 0.75, 1]
HE = 2.6


def g(t):
    return np.stack([0.5 + 3 * S, 0.5 + 1.0 * t + 0.2 * np.sin(math.pi * S) * (1 - t)], axis=1)


def lift(t):
    base = g(t)
    return np.concatenate([base, (HE + 0.12 * np.sin(2 * math.pi * S + t))[:, None]], axis=1)


def P(p):
    p = np.atleast_2d(np.asarray(p, dtype=float))
    h = p[:, 2] if p.shape[1] == 3 else np.zeros(len(p))
    return np.stack([p[:, 0] + 0.5 * p[:, 1], 0.32 * p[:, 1] + h], axis=1)


for t in TS:
    b, e = g(t), lift(t)
    assert np.allclose(e[:, :2], b)                      # p of the lift is g_t
    assert (b[:, 0] > 0).all() and (b[:, 0] < 4).all() and (b[:, 1] > 0).all() and (b[:, 1] < 2).all()
assert np.allclose(lift(0)[:, 2], HE + 0.12 * np.sin(2 * math.pi * S))
# in the picture each lift stays inside the drawn sheet E
for t in TS:
    q = P(lift(t))
    v = (q[:, 1] - HE) / 0.32
    u = q[:, 0] - 0.5 * v
    assert (v > 0).all() and (v < 2).all() and (u > 0).all() and (u < 4).all()

CORNERS = [(0, 0), (4, 0), (4, 2), (0, 2)]

ALT = ("Two tinted parallelograms, one above the other, like two sheets seen from the side. The lower one is "
       "labelled B and holds five curves from a lower curve g zero to an upper curve g one. The upper one is "
       "labelled E and holds five wavy curves, one above each curve below; the first of them, tilde g zero, is "
       "thick. Grey dashed vertical lines join three points of tilde g zero to g zero, and an arrow labelled p "
       "points down from E to B.")


@figure("g10-fibr-lifting", size=(FULL * 0.85, 2.9), alt=ALT)
def plot(c):
    for h, col in ((0.0, "series1"), (HE, "series2")):
        c.region(P([(x, y, h) for x, y in CORNERS]), color=col, k=0.9, edge="muted", width=0.5)
    for i, t in enumerate(TS):
        w = 1.6 if i == 0 else 0.8
        c.path(P(g(t)), color="series1", width=1.0 if i in (0, 4) else 0.7)
        c.path(P(lift(t)), color="series2", width=w)
    for k in (0, 60, 120):
        e = lift(0)[k]
        c.helper(P(e)[0], P((e[0], e[1], 0.0))[0])
    c.label(P((4.0, 2.0, 0.0))[0], "B", pos="right", gap=4)
    c.label(P((4.0, 2.0, HE))[0], "E", pos="right", gap=4)
    c.label(P(g(0)[-1])[0], "g_0", pos="right", gap=3, size="footnotesize")
    c.label(P(g(1)[-1])[0], "g_1", pos="right", gap=3, size="footnotesize")
    c.label(P(lift(0)[30])[0], r"\tilde{g}_0", pos="below", gap=3, size="footnotesize")
    top, bot = P((4.6, 1.0, HE - 0.35))[0], P((4.6, 1.0, 0.45))[0]
    c.arrow(top, bot, label="p", pos="right", at=0.5)
    c.view(-0.3, 6.0, -0.4, 3.8)
