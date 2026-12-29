"""C17, Chapter 7, fig:lpcx-hoffman. A thin wedge and a point whose distance is large against its residuals.

With theta = pi/18, a_1 = (-sin theta, cos theta), a_2 = (0, -1) and b = 0, the set P = {x : A x <= 0} is the wedge
between the rays of the angles 0 and theta. The point x = -(cos(theta/2), sin(theta/2)) has distance 1 from P (the
nearest point is 0), and both residuals equal sin(theta/2) = 0.087. The program checks these numbers, the feet of
the perpendiculars from x to the two boundary lines, and the ratio 1 / (sqrt(2) sin(theta/2)) = 8.113, which is the
Hoffman constant of A.
"""

import math

import numpy as np

from mhb.figlib import figure

TH = math.pi / 18
A = np.array([[-math.sin(TH), math.cos(TH)], [0.0, -1.0]])
X = -np.array([math.cos(TH / 2), math.sin(TH / 2)])
RES = A @ X
assert np.allclose(RES, [math.sin(TH / 2)] * 2) and abs(RES[0] - 0.0872) < 1e-4
FEET = [X - r * a for r, a in zip(RES, A)]           # the rows have norm 1
for f, a in zip(FEET, A):
    assert abs(a @ f) < 1e-12
RATIO = 1 / np.linalg.norm(RES)
assert abs(RATIO - 8.113) < 1e-3
L = 2.6
TIP = (L * math.cos(TH), L * math.sin(TH))

ZOOM = (-1.13, -0.87, -0.2, 0.06)                     # the window of the right panel, around x
assert all(ZOOM[0] < f[0] < ZOOM[1] and ZOOM[2] < f[1] < ZOOM[3] for f in FEET)

ALT = ("Two panels. Left: a thin shaded wedge P opens to the right from the origin, between a horizontal ray and a "
       "ray at a small angle theta above it. The point x lies at distance 1 to the left of the origin, on the "
       "extension of the bisector, and the two boundary lines are extended to the left as thin lines. Right: an "
       "enlarged view near x, where two short dashed segments join x at right angles to the two extended lines.")


def lines(c, x0):
    """The two boundary lines of P, extended to the left down to the abscissa x0."""
    c.segment((x0, 0), (0, 0), color="muted", width=0.4)
    c.segment((x0, x0 * math.tan(TH)), (0, 0), color="muted", width=0.4)


@figure("c17-lpcx-hoffman", size=(3.75, 1.45), panels=2, share=False, ratios=(2.9, 1.0), alt=ALT)
def hoffman(a, b):
    a.view(-1.3, 2.7, -0.42, 0.55)
    a.region([(0, 0), (L, 0), TIP], color="accent")
    a.segment((0, 0), (L, 0), color="accent", width=0.9)
    a.segment((0, 0), TIP, color="accent", width=0.9)
    lines(a, -1.25)
    a.segment(tuple(X), (0, 0), color="ink", width=0.5)
    a.point(tuple(X))
    a.label(tuple(X), "x", pos="below", gap=11)
    a.point((0, 0), r=1.4)
    a.label((0, 0), "0", pos="below", gap=4)
    a.label((-0.5, -0.04), "t = 1", pos="below", gap=4)
    a.label((2.25, 0.2), "P", pos="center")
    a.arc((0, 0), 1.6, 0, math.degrees(TH), color="ink", width=0.5)
    a.label((1.6, 0.13), r"\theta", pos="right", gap=2)
    a.polygon([(ZOOM[0], ZOOM[2]), (ZOOM[1], ZOOM[2]), (ZOOM[1], ZOOM[3]), (ZOOM[0], ZOOM[3])], color="muted",
              width=0.4)
    b.view(*ZOOM)
    b.segment((ZOOM[0], 0), (ZOOM[1], 0), color="muted", width=0.5)
    b.segment((ZOOM[0], ZOOM[0] * math.tan(TH)), (ZOOM[1], ZOOM[1] * math.tan(TH)), color="muted", width=0.5)
    b.segment(tuple(X), (ZOOM[1], ZOOM[1] * math.tan(TH / 2)), color="ink", width=0.5)
    for f in FEET:
        b.segment(tuple(X), tuple(f), color="ink", width=0.9, dash="dashed")
        b.right_angle(tuple(f), tuple(X), (f[0] + 0.05, f[1] + 0.05 * (f[1] / f[0] if f[1] else 0)), s=4)
    b.point(tuple(X))
    b.label(tuple(X), "x", pos="left", gap=3)
    b.label((-0.99, 0.032), r"\sin(\theta/2)", pos="right", gap=2)
