"""N15, Chapter 6, fig:lvpb-separate. The function p, the cut-off function and the weights along the real axis.

The program checks the levels, the place of the slope of the cut-off function, and that the two weights agree on K.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A, X0, X1 = 2.0, -2.05, 2.62
FALL = (1.65, 1.85, 2.2, 2.45)  # the cut-off function is 0, then 1, then 0


def p(x):
    return x ** 2 - 1.2


C = p(A) / 2
ROOT = np.sqrt(C / 2 + 1.2)


def chi(x):
    u = np.interp(x, FALL, (0, 1, 1, 0))
    return u * u * (3 - 2 * u)


def weight(x, t):
    return t * np.maximum(p(x) - C / 2, 0) + 2 * np.log(np.abs(x - A))


k = np.linspace(-1, 1, 201)
assert np.isclose(C, 1.4) and np.isclose(p(ROOT), C / 2)
assert np.all(p(k) < 0) and np.allclose(weight(k, 1), weight(k, 3))
assert all(p(x) > C for x in FALL) and FALL[1] < A < FALL[2]

ALT = ("Two charts over the real axis. Left: a parabola that is negative on the thick segment K from -1 to 1, with two "
       "dashed horizontal lines at the heights c/2 and c. Below it the function chi goes up to 1 near the point a = 2 "
       "and down again. Two narrow shaded strips mark where it goes up and down. Right: two curves that agree over K "
       "and near it. On both sides the curve for t = 3 is higher than the curve for t = 1. At a both go down without "
       "bound.")


@figure("n15-lvpb-separate", size=(WIDE * 1.15, 2.7), panels=2, aspect="auto", share=False, alt=ALT)
def separate(a, b):
    base = -4.3
    a.view(-2.5, 3.15, base - 1.0, 6.2)
    for u, v in (FALL[:2], FALL[2:]):
        a.region([(u, base), (v, base), (v, 5.4), (u, 5.4)], k=0.72)
    a.axes(X0, X1, 0, 5.4, xlabel="x", ylabel="", xticks=(), yticks=(), zero="", over=0.2)
    x = np.linspace(X0, 2.5, 120)
    a.path(np.column_stack([x, p(x)]), color="accent", width=1.3)
    for y, s in ((C, "c"), (C / 2, "c/2")):
        a.path([(X0, y), (X1, y)], color="muted", width=0.6, dash="dashed")
        a.label((X0, y + (0.12 if s == "c" else -0.12)), s, pos="left", size="footnotesize")
    a.label((-1.95, p(1.95)), "p", pos="right", color="accent", gap=6)
    a.path([(X0, base), (X1 + 0.2, base)], color="ink", width=0.5, arrow="->")
    q = np.concatenate([[X0], np.linspace(FALL[0], FALL[1], 15), np.linspace(FALL[2], FALL[3], 15), [X1]])
    a.path(np.column_stack([q, base + 1.9 * chi(q)]), color="ink", width=1.2)
    a.label((1.55, base + 1.3), r"\chi", pos="left", size="footnotesize")
    for c, y in ((a, 0), (b, 0)):
        c.path([(-1, y), (1, y)], color="ink", width=2.4)
    a.label((-0.28, 0), "K", pos="below", size="footnotesize", gap=4)
    a.point((A, base), r=1.8)
    a.label((A, base), "a", pos="below", size="footnotesize", gap=4)
    top, low = 9.0, -5.0
    b.view(-2.5, 3.15, low - 1.2, top + 1.0)
    b.axes(X0, X1, low, top, xlabel="x", ylabel="", xticks=(), yticks=(), zero="", over=0.2)
    b.label((-0.55, 0), "K", pos="below", size="footnotesize", gap=4)
    b.path([(A, low), (A, top)], color="muted", width=0.6, dash="dashed")
    b.label((A, low), "a", pos="below", size="footnotesize")
    for t, dash, col in ((1, "dashed", "ink"), (3, "solid", "accent")):
        for u, v in ((X0, A - 1e-3), (A + 1e-3, X1)):
            near = np.geomspace(1e-3, 0.4, 60) * (1 if u > A else -1)
            x = np.concatenate([np.linspace(u, v, 160), A + near])
            x = np.sort(x[(x >= u) & (x <= v)])
            y = weight(x, t)
            ok = (y >= low) & (y <= top)
            b.path(np.column_stack([x[ok], y[ok]]), color=col, width=1.2, dash=dash)
    b.label((-1.75, weight(-1.75, 3)), "t = 3", pos="right", size="footnotesize", color="accent", gap=5)
    b.label((-1.88, 2.0), "t = 1", pos="center", size="footnotesize")
    a.caption, b.caption = "the choice of the cut-off", "the weights"
