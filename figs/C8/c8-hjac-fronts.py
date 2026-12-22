"""C8, Chapter 9, fig:hjac-fronts. Huygens's construction of the front S = 0.3 from the front S = 0.

U = y, E = 1, and S as in fig:hjac-opening. The curve of the g_E-distance d about q0 consists of the points that the
motions of the energy E from q0 reach with the reduced action d: with v0^2 = 2(1 - y0) and the slope angle a, solve
v0^2 t - v0 sin(a) t^2 + t^3/3 = d. The program asserts that the largest S on each curve is 0.3 to 1e-6 and that it is
reached at the end of the ray from q0.
"""

import math

import numpy as np
from hjackit import TOP, front, s_value

from mhb.figlib import figure, style

D = 0.3


def reach(x0, y0, a):
    v = math.sqrt(2 * (1 - y0))
    t = D / v ** 2
    for _ in range(50):
        g = v * v * t - v * math.sin(a) * t * t + t ** 3 / 3 - D
        t -= g / (v * v - 2 * v * math.sin(a) * t + t * t)
    assert abs(v * v * t - v * math.sin(a) * t * t + t ** 3 / 3 - D) < 1e-12
    return x0 + v * math.cos(a) * t, y0 + v * math.sin(a) * t - t * t / 2


STARTS = [front(0, y, y, 1)[0] for y in (-0.66, -0.42, -0.18, 0.05, 0.27)]
SPHERES, ENDS = [], []
for x0, y0 in STARTS:
    ring = [reach(x0, y0, a) for a in np.linspace(0, 2 * math.pi, 3601)]
    vals = [s_value(x, y) for x, y in ring]
    end = reach(x0, y0, math.atan2(math.sqrt(1.36 - 2 * y0), 0.8))
    assert max(y for _, y in ring) < TOP
    assert abs(max(vals) - D) < 1e-6 and abs(s_value(*end) - D) < 1e-9
    SPHERES.append(ring[::25])
    ENDS.append(end)

ALT = ("Two curves run from the lower right to the upper left. From five dots on the lower one, small round curves "
       "are drawn, larger at the top than at the bottom, and arrows lead from the dots to the points where the round "
       "curves touch the upper curve.")


@figure("c8-hjac-fronts", size=(4.3, 2.8), alt=ALT)
def fronts(c):
    for ring in SPHERES:
        c.path(ring, color="muted", width=style.VECTOR, closed=True)
    low, high = front(0, -0.85, 0.5, 80), front(D, -0.8, 0.6, 80)
    c.path(low, color="ink", width=style.CURVE)
    c.curve(high)
    for p, q in zip(STARTS, ENDS):
        c.path([p, q], color="ink", width=style.VECTOR, arrow="->")
        c.point(p, color="ink", r=1.7)
    c.label(low[0], "S = 0", pos="below", size="footnotesize")
    c.label(high[0], "S = 0.3", pos="right", size="footnotesize", gap=3)
