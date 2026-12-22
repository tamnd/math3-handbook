"""G6, Chapter 1, fig:rsurf-real-hyperelliptic. The real points of y^2 = x^5 - 1 and the branch points in the x-plane.

(a) The real points, drawn as x = (1 + y^2)^(1/5) for |y| <= 3.2, which is the whole real curve for x <= 1.62 since
x^5 - 1 < 0 for x < 1. The dashed segment is the vertical tangent at (1, 0). The axes have different scales.
(b) The x-plane with the five roots of x^5 = 1 on the grey unit circle, the small loop |x - 1| = 1/2 and the large
loop |x| = 2, each with an arrow. The program checks that the real curve is symmetric under y -> -y, that it has no
point with x < 1, that dx/dy = 0 at (1, 0), so the tangent is vertical and y is a chart there, that the small loop
encloses the root 1 and no other and the large loop all five, and, by continuing y = sqrt(x^5 - 1) step by step
along each loop, that the value of y at the end is minus the value at the start.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

YS = np.linspace(-3.2, 3.2, 401)
XS = (1 + YS ** 2) ** 0.2
assert np.allclose(XS ** 5 - 1, YS ** 2) and np.allclose(XS, XS[::-1])
assert all(x ** 5 - 1 < 0 for x in np.linspace(-3, 0.999, 200))
FX, FY = -5 * 1 ** 4, 2 * 0          # the gradient of y^2 - x^5 + 1 at (1, 0)
assert FY == 0 and FX != 0              # vertical tangent; x is a function of y near (1, 0), so y is a chart
ROOTS = [cmath.exp(2j * math.pi * k / 5) for k in range(5)]
assert [abs(r - 1) < 0.5 for r in ROOTS] == [True, False, False, False, False]
assert min(abs(r - 1) for r in ROOTS[1:]) > 0.5 + 0.6
assert all(abs(r) < 2 for r in ROOTS)


def continue_sqrt(path):
    """Follow y with y^2 = x^5 - 1 along the path, taking at each step the root nearer the last value."""
    y = cmath.sqrt(path[0] ** 5 - 1)
    y0 = y
    for x in path[1:]:
        s = cmath.sqrt(x ** 5 - 1)
        y = s if abs(s - y) < abs(s + y) else -s
    return y0, y


for c, r in ((1, 0.5), (0, 2)):
    loop = [c + r * cmath.exp(1j * t) for t in np.linspace(0, 2 * math.pi, 4001)]
    y0, y1 = continue_sqrt(loop)
    assert abs(y1 + y0) < 1e-6 and abs(y0) > 0.1

ALT = ("Two panels. (a) Axes x and y. A curve opens to the right from the point (1, 0), where it is vertical, with "
       "one arm going up and one going down, mirror images in the x axis. A short dashed vertical segment is its "
       "tangent at (1, 0). (b) The complex x-plane with five dots on a grey unit circle, the fifth roots of 1. A "
       "small accent circle with an arrow goes round the dot at 1 only, and a large accent circle of radius 2 with "
       "an arrow goes round all five.")


@figure("g6-rsurf-real-hyperelliptic", size=(FULL * 0.95, 2.3), panels=2, ratios=(0.8, 1.0), share=False, alt=ALT)
def plot(a, b):
    a.axes(0, 1.8, -3.3, 3.3, xticks=[1], yticks=[-3, 3], over=0.25, zero="", bare=("x1",))
    a.curve(np.stack([XS, YS], axis=1), color="accent")
    a.segment((1, -1.1), (1, 1.1), color="ink", width=0.6, dash="dashed")
    a.point((1, 0), r=1.8)
    a.label((1, 0), "(1, 0)", pos="below left", size="footnotesize", gap=3.0)
    a.label((1.0, 2.4), "y^2 = x^5 - 1", pos="left", size="footnotesize")
    a.aspect = "auto"

    b.path([(-2.4, 0), (2.5, 0)], color="light", width=0.5)
    b.path([(0, -2.4), (0, 2.5)], color="light", width=0.5)
    b.circle((0, 0), 1.0, color="muted", width=0.5)
    for r in ROOTS:
        b.point((r.real, r.imag), r=1.8)
    b.label((1, 0), "1", pos="below left", size="footnotesize")
    b.circle((1, 0), 0.5, color="accent", width=1.1)
    b.circle((0, 0), 2.0, color="accent", width=1.1)
    for c, r, t in ((1, 0.5, 70), (0, 2.0, 55)):
        p, q = math.radians(t), math.radians(t) + (0.35 if r < 1 else 0.09)
        b.arrow((c + r * math.cos(p), r * math.sin(p)), (c + r * math.cos(q), r * math.sin(q)), color="accent",
                width=1.1)
    b.segment((0.88, -0.52), (0.76, -1.17), color="muted", width=0.5)
    b.label((0.04, -1.32), "|x - 1| = 1/2", pos="right", size="scriptsize", gap=0.8)
    b.label((-1.45, -1.45), "|x| = 2", pos="below left", size="footnotesize")
