"""N10, Chapter 5, fig:bif-flip. The second iterate of the logistic map near its flip at mu = 3.

For f(x) = mu x (1 - x) the fixed point p = 1 - 1/mu has multiplier 2 - mu, so (f^2)'(p) = (2 - mu)^2. The program
checks p = 0.6552 and slope 0.81 at mu = 2.9, p = 2/3 and slope 1 at mu = 3, p = 0.6875 and slope 1.44 at mu = 3.2,
and the 2-cycle 0.5130, 0.7995 at mu = 3.2 (ex:orb-logistic-two-cycle). At mu = 3 the cubic term of f^2 - x at p
is negative, -2c (x - p)^3 with c > 0 in the coordinates of prop:bif-logistic-flip, so f^2 crosses the diagonal.
It also checks that for mu = 2.9 the only fixed point of f^2 in the window is p.
"""

from mhb.figlib import FULL, figure, style

from n10bif import logistic_two_cycle
from n10kit import draw_graph, iterate, logistic

A, B = 0.45, 0.88
MUS = (2.9, 3.0, 3.2)
for mu, pv, sl in ((2.9, 0.6552, 0.81), (3.0, 2 / 3, 1.0), (3.2, 0.6875, 1.44)):
    p = 1 - 1 / mu
    assert abs(p - pv) < 5e-5 and abs((2 - mu) ** 2 - sl) < 1e-12
    g = iterate(logistic(mu), 2)
    h = 1e-5
    assert abs((g(p + h) - g(p - h)) / (2 * h) - sl) < 1e-6
P, Q = logistic_two_cycle(3.2)
assert abs(P - 0.5130) < 5e-5 and abs(Q - 0.7995) < 5e-5
g3 = iterate(logistic(3.0), 2)
d = 0.05
assert g3(2 / 3 + d) - (2 / 3 + d) < 0 < g3(2 / 3 - d) - (2 / 3 - d)
g29 = iterate(logistic(2.9), 2)
sgn = [g29(A + (B - A) * k / 1000) - (A + (B - A) * k / 1000) for k in range(1001)]
assert sum(1 for u, v in zip(sgn, sgn[1:]) if u * v <= 0) == 1

ALT = ("Three panels, each with the dashed diagonal and the graph of the second iterate of the logistic map on a "
       "window around the fixed point. At mu = 2.9 the graph crosses the diagonal once, with a slope a little below "
       "1. At mu = 3 it touches the diagonal and crosses it. At mu = 3.2 it crosses the diagonal three times: "
       "steeply at the hollow middle point and at two solid points of the 2-cycle on either side.")


@figure("n10-bif-flip", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def flip(a, b, c):
    for cv, mu in zip((a, b, c), MUS):
        pad = 0.06 * (B - A)
        cv.view(A - pad, B + 2 * pad, A - pad, B + 2 * pad)
        cv.axes(A, B, A, B, xlabel="x", ylabel="", xticks=(0.5, 0.8), yticks=(0.5, 0.8), origin=(A, A), zero="",
                over=0.02)
        cv.path([(A, A), (B, B)], color="muted", width=style.CTRL, dash="dashed")
        draw_graph(cv, iterate(logistic(mu), 2), A, B, color="accent", width=style.CURVE)
        p = 1 - 1 / mu
        cv.point((p, p), r=1.7, hollow=mu > 3)
        cv.caption = rf"$\mu = {mu:g}$"
    c.point((P, P), r=1.7)
    c.point((Q, Q), r=1.7)
