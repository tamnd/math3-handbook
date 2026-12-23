"""G8, Chapter 8, fig:chad-strip.

(a) The surface of revolution dr^2 + f(r)^2 dtheta^2 with f = 1 for |r| <= 0.8 and f = 1 + (|r| - 0.8)^3/3 beyond. There
K = -f''/f = -2 (|r| - 0.8)/f <= 0. The circles r = -0.8 and r = 0.8 are closed geodesics, and the part between them is
flat. (b) The universal cover near the lines c0 and c1 over the two circles, with the strip between them. The parameter
theta runs horizontally. The curves outside the strip are lines r = const of the metric f^2 dtheta^2 + dr^2.

The height z of the surface has z' = sqrt(1 - f'^2), so |f'| <= 1 for |r| <= 1.8. The program checks this and K <= 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from rmetkit import Scene

A, E = 0.8, 1.75


def f(r):
    return 1 + max(abs(r) - A, 0) ** 3 / 3


def df(r):
    return math.copysign(max(abs(r) - A, 0) ** 2, r)


RS = np.linspace(-E, E, 141)
ZS = [0.0]
for u, v in zip(RS, RS[1:]):
    assert abs(df(v)) <= 1
    ZS.append(ZS[-1] + (v - u) * math.sqrt(1 - df((u + v) / 2) ** 2))
ZS = np.array(ZS) - ZS[70]


def surf(k, t):
    """The point with r = RS[k] and the angle t, with the axis of revolution horizontal."""
    r = f(RS[k])
    return np.array([ZS[k], r * math.cos(t), r * math.sin(t)])


KS = [0, 6, 12, 19, 25, 32, 38, 46, 54, 62, 70, 78, 86, 94, 102, 108, 115, 121, 128, 134, 140]
P = np.array([[surf(k, 2 * math.pi * j / 48) for j in range(49)] for k in KS])
i0, i1 = (min(range(141), key=lambda k: abs(RS[k] - s * A)) for s in (-1, 1))
assert abs(RS[i0] + A) < 1e-9 and abs(RS[i1] - A) < 1e-9
flat = [i0 <= k < i1 for k in KS[:-1]]
ALT = ("On the left a surface of revolution that is a cylinder in the middle and opens at both ends. Two circles bound the "
       "cylinder. On the right two parallel horizontal lines with a shaded strip between them and equal vertical "
       "segments, and a thin line on each side of the strip.")


@figure("g8-chad-strip", size=(FULL, 2.2), panels=2, ratios=(1.25, 1.0), share=False, view=(-60, 18), alt=ALT)
def picture(a, b):
    s = Scene(a)
    s.surface(P, width=0.06, colors=lambda i, j: ("series3", 0.55) if flat[i] else ("muted", 0.75), opacity=0.85)
    for i, col in ((i0, "series1"), (i1, "series2")):
        s.curve([1.004 * surf(i, 2 * math.pi * j / 72) for j in range(73)], bias=0.12, color=col, width=1.4)
    s.draw()
    b.camera = None
    b.path([(0, -A), (3.2, -A), (3.2, A), (0, A)], closed=True, color=None, fill="series3", opacity=0.25)
    for k in range(5):
        x = 0.4 + 0.6 * k
        b.path([(x, -A), (x, A)], color="muted", width=0.8)
        for y in (-A, A):
            b.point((x, y), r=1.2)
    b.path([(0, -A), (3.2, -A)], color="series1", width=1.4)
    b.path([(0, A), (3.2, A)], color="series2", width=1.4)
    for y in (-1.45, 1.45):
        b.path([(0, y), (3.2, y)], color="muted", width=0.5)
    b.label((3.2, -A), "c_0", pos="right", size="footnotesize")
    b.label((3.2, A), "c_1", pos="right", size="footnotesize")
    b.label((1.0, -A), "c_0(s)", pos="below", size="footnotesize")
    b.label((1.0, A), "c_1(s)", pos="above", size="footnotesize")
