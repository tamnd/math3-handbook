"""C8, Chapter 3, fig:varp-refraction. The fastest path from A = (0, 1) to B = (2, -1), speeds 1 and 0.75.

The time to B through (x, 0) is sqrt(x^2 + 1) + sqrt((2 - x)^2 + 1)/0.75. The program finds the zero of its derivative
and asserts x = 1.270505, the time 3.267251 against 3.299832 for the straight segment, the law
sin(alpha_1)/v_1 = sin(alpha_2)/v_2 to 1e-10, and that no x on a grid is faster.
"""

import math

from varpkit import bisect

from mhb.figlib import figure, style

V1, V2 = 1.0, 0.75


def time(x):
    return math.hypot(x, 1) / V1 + math.hypot(2 - x, 1) / V2


X = bisect(lambda x: x / math.hypot(x, 1) / V1 - (2 - x) / math.hypot(2 - x, 1) / V2, 0, 2)
S1, S2 = X / math.hypot(X, 1), (2 - X) / math.hypot(2 - X, 1)
assert abs(X - 1.270505) < 5e-7 and abs(S1 / V1 - S2 / V2) < 1e-10
assert abs(time(X) - 3.267251) < 5e-7 and abs(time(1) - 3.299832) < 5e-7
assert all(time(k / 100) >= time(X) for k in range(201))

ALT = ("A horizontal line separates a white upper half from a shaded lower half. A path goes from A on the upper left "
       "down to the line and then more steeply to B on the lower right. A dashed vertical line through the crossing "
       "point marks the angles alpha 1 above and alpha 2 below. A dashed straight segment joins A and B.")


@figure("c8-varp-refraction", size=(4.6, 3.2), alt=ALT)
def refraction(c):
    a, b, o = (0, 1), (2, -1), (X, 0)
    c.region([(-0.35, 0), (2.5, 0), (2.5, -1.15), (-0.35, -1.15)], color="accent", k=0.85)
    c.segment((-0.35, 0), (2.5, 0), color="ink", width=style.VECTOR)
    c.segment((X, 0.95), (X, -0.95), color="muted", width=style.CTRL, dash="dashed")
    c.segment(a, b, color="muted", width=style.CTRL, dash="dashed")
    c.curve([a, o, b])
    c.angle(o, (X, 1), a, r=20)
    c.angle(o, (X, -1), b, r=22)
    c.label((X - 0.11, 0.29), r"\alpha_1", pos="center", size="footnotesize")
    c.label((X + 0.21, -0.17), r"\alpha_2", pos="center", size="footnotesize")
    c.point(a, "A", pos="left", color="ink")
    c.point(b, "B", pos="right", color="ink")
    c.point(o, color="ink")
    c.label((-0.3, 0.1), "v_1 = 1", pos="above right", size="footnotesize", gap=1)
    c.label((-0.3, -0.1), "v_2 = 0.75", pos="below right", size="footnotesize", gap=1)
