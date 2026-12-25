"""C8, Chapter 9, fig:hjac-opening. The fronts and the rays of one solution of the Hamilton-Jacobi equation.

A unit mass in U = y with E = 1 and p_x = 0.8. S = 0.8 x - (1.36 - 2y)^(3/2)/3 has |grad S|^2 = 2(1 - y) (asserted in
hjackit). The program asserts that each ray crosses each front at a right angle to 1e-6.
"""

import numpy as np
from hjackit import TOP, front, ray, s_value

from mhb.figlib import figure, style

LOW = -0.75
LEVELS = [-1.2 + 0.4 * k for k in range(10)]
TURNS = [0.35 + 0.55 * k for k in range(8)]
for xt in TURNS:
    pts = np.array(ray(xt, 1.6, 0.1, 400))
    mid, d = (pts[1:] + pts[:-1]) / 2, pts[1:] - pts[:-1]
    h = 1e-6
    for (x, y), (dx, dy) in zip(mid[::40], d[::40]):
        gx = (s_value(x + h, y) - s_value(x - h, y)) / (2 * h)
        gy = (s_value(x, y + h) - s_value(x, y - h)) / (2 * h)
        assert abs(gx * dy - gy * dx) < 1e-6

ALT = ("Black curves in a strip below a dashed horizontal line; they run steeply from the lower right to the upper left "
       "and end at the line at right angles to it. Coloured arcs of parabolas rise from the lower left, cross every "
       "black curve at a right angle and touch the dashed line.")


@figure("c8-hjac-opening", size=(4.4, 2.3), alt=ALT)
def opening(c):
    c.axes(0, 3.2, LOW, TOP + 0.2, xlabel="x", ylabel="y", xticks=(1, 2, 3), yticks=(), origin=(0, LOW), zero="")

    def inside(pts):
        return [p for p in pts if 0 <= p[0] <= 3.1]
    for s in LEVELS:
        pts = inside(front(s, LOW, TOP, 300))
        if len(pts) > 2:
            c.path(pts[::6] + [pts[-1]], color="ink", width=style.VECTOR)
    for xt in TURNS:
        pts = inside(ray(xt, 1.69, 0.0, 200))
        if len(pts) > 40:
            k = len(pts) // 2
            c.curve(pts)
            c.path(pts[k - 12:k + 1], color="accent", width=style.CURVE, arrow="->")
    c.segment((0, TOP), (3.1, TOP), color="muted", width=style.CTRL, dash="dashed")
    c.label((3.1, TOP), r"y = 0.68", pos="above left", size="footnotesize")
