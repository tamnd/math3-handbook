"""N4, Chapter 1, fig:foe-bernoulli. The Bernoulli equation y' = y - t y^2 and the linear equation w' + w = t.

With w = 1/y the Bernoulli equation becomes w' + w = t (@ex:foe-bernoulli-linear), with the solutions
w = t - 1 + C e^(-t). The starting values y(0) = 2, 1, 1/2, -1, -2 give C = 1 + 1/y(0) = 3/2, 2, 3, 0, 1/2.
Panel (a) draws w, panel (b) draws y = 1/w, cut near the zeros of w. The program checks the two equations by
central differences, and that the solutions with y(0) < 0 leave to minus infinity where w = 0: at t = 1 for
y(0) = -1 and near t = 0.768 for y(0) = -2.
"""

import math

from mhb.figlib import HALF, figure, style

STARTS = (2.0, 1.0, 0.5, -1.0, -2.0)


def w_of(y0):
    cc = 1 + 1 / y0
    return lambda t: t - 1 + cc * math.exp(-t)


for y0 in STARTS:
    w = w_of(y0)
    for t in (0.3, 1.7, 3.1):
        d = 1e-5
        assert abs((w(t + d) - w(t - d)) / (2 * d) + w(t) - t) < 1e-6
        if abs(w(t)) > 0.1:
            y, yp = 1 / w(t), (1 / w(t + d) - 1 / w(t - d)) / (2 * d)
            assert abs(yp - (y - t * y * y)) < 1e-5
assert w_of(-1.0)(1.0) == 0
lo, hi = 0.5, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (lo, mid) if w_of(-2.0)(mid) > 0 else (mid, hi)
assert abs(lo - 0.768) < 0.001, lo
POLE = {-1.0: 1.0, -2.0: lo}

ALT = ("Two panels. On the left, five curves of the linear equation: the lowest is the line w = t - 1 itself, the "
       "other four approach it, and two of the five cross zero. On the right, the five curves y = 1/w of the "
       "Bernoulli equation. Three start above zero and decay toward zero. Two start below zero and fall to minus "
       "infinity at about t = 0.77 and t = 1.")
H_IN = 2.2


@figure("n4-foe-bernoulli", size=(2 * HALF, H_IN), panels=2, share=False, aspect="auto", alt=ALT)
def bernoulli(a, b):
    a.view(-0.3, 4.6, -1.4, 3.6)
    a.axes(0, 4, -1.2, 3.2, xlabel="t", ylabel="w", xticks=[1, 2, 3, 4], yticks=[-1, 1, 2, 3], halo=True)
    a.segment((0, -1), (4, 3), color="muted", width=style.CTRL, dash="dashed")
    for y0 in STARTS:
        a.function(w_of(y0), 0, 4, n=200, color="accent" if y0 < 0 else "ink",
                   width=style.CURVE if y0 < 0 else style.VECTOR)
    a.caption = r"$w' + w = t$"
    b.view(-0.3, 4.6, -3.4, 2.8)
    b.axes(0, 4, -3.2, 2.4, xlabel="t", ylabel="y", xticks=[1, 2, 3, 4], yticks=[-3, -2, -1, 1, 2], halo=True)
    for y0 in STARTS:
        w = w_of(y0)
        end = POLE.get(y0, 4.0) - (1e-3 if y0 < 0 else 0)
        b.function(lambda t, w=w: 1 / w(t), 0, end, n=800, ymax=3.2,
                   color="accent" if y0 < 0 else "ink", width=style.CURVE if y0 < 0 else style.VECTOR)
    for t in POLE.values():
        b.segment((t, -3.2), (t, 0), color="muted", width=style.CTRL, dash="dashed")
    b.caption = r"$y' = y - t y^2$"
