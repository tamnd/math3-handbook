"""N4, Chapter 11, fig:phpl-lotka-volterra. Closed orbits of x' = x(2 - y), y' = y(x - 1).

Each orbit starts at (x0, 2) with x0 > 1, where it crosses the line y = 2 upward, and is cut at its next upward
crossing of that line to the right of x = 1, found by rk4 with h = 0.001. The program checks that the orbit closes,
that H = x - ln x + y - 2 ln y stays constant along it to 1e-5, and that the averages of x and y over one period are
1 and 2 to 1e-3, as thm:phpl-lotka-volterra says.
"""

import math

import numpy as np
from phplkit import step, tolist

from mhb.figlib import WIDE, figure, style

X0S = (1.25, 1.5, 2.0, 3.0, 4.0)
H_STEP = 0.001


def lv(p):
    return np.array([p[0] * (2 - p[1]), p[1] * (p[0] - 1)])


def H(p):
    return p[0] - math.log(p[0]) + p[1] - 2 * math.log(p[1])


def cycle(x0):
    p = np.array([x0, 2.0])
    pts = [p]
    t = 0.0
    while True:
        q = step(lv, p, H_STEP)
        t += H_STEP
        if t > 10 * H_STEP and p[1] < 2 <= q[1] and q[0] > 1:
            fr = (2 - p[1]) / (q[1] - p[1])
            pts.append(p + fr * (q - p))
            return np.array(pts), t - H_STEP + fr * H_STEP
        pts.append(q)
        p = q


CYCLES = {}
for x0 in X0S:
    pts, T = cycle(x0)
    assert np.linalg.norm(pts[-1] - pts[0]) < 1e-5
    hs = [H(p) for p in pts]
    assert max(hs) - min(hs) < 1e-5
    assert abs(pts[:-1, 0].mean() - 1) < 1e-3 and abs(pts[:-1, 1].mean() - 2) < 1e-3
    CYCLES[x0] = pts

BOX = (0.0, 4.6, 0.0, 6.2)

ALT = ("Five nested closed curves in the quadrant around a dot at (1, 2), the largest reaching from near the y axis "
       "to x = 4 and from near the x axis to y about 5.7. A vertical and a horizontal dashed line through the dot "
       "cut the quadrant into four parts. Arrows show counterclockwise motion; the middle curve is in accent.")


@figure("n4-phpl-lotka-volterra", size=(WIDE, 2.7), alt=ALT)
def lotka(c):
    c.view(-0.1, 4.8, -0.1, 6.4)
    c.axes(0, 4.6, 0, 6.2, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4], yticks=[2, 4, 6], zero="0")
    c.segment((1, 0), (1, 6.2), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0, 2), (4.6, 2), color="muted", width=style.CONSTR, dash="dashed")
    for x0, pts in CYCLES.items():
        col = "accent" if x0 == 2.0 else "ink"
        w = style.CURVE if x0 == 2.0 else style.CTRL
        c.path(tolist(pts[::20]), color=col, width=w, closed=True)
        top = int(np.argmax(pts[:, 1]))
        a, b = pts[top], pts[min(top + 60, len(pts) - 1)]
        c.arrow((float(a[0]), float(a[1])), (float(b[0]), float(b[1])), color=col, width=style.CTRL)
    c.point((1, 2), color="ink", r=2.0)
