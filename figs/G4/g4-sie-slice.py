"""G4, Chapter 3, fig:sie-slice.

Two panels. (a) The unit circle S^1 in the plane, with the polar grid of the annulus 0.5 < r < 1.5: the circles
r = 0.5, 0.75, ..., 1.5 and the rays at the angles k pi / 8. The ray at the angle pi is left out of the chart.
(b) The image of the annulus without that ray under the slice chart phi(r cos theta, r sin theta) = (theta, r - 1), the
rectangle (-pi, pi) x (-0.5, 0.5). The circle goes to the segment r - 1 = 0, and the grid becomes straight.

The program checks that phi maps points of S^1 to points with second coordinate 0, and that phi o phi^{-1} is the
identity at sample points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def phi(p):
    return np.array([math.atan2(p[1], p[0]), math.hypot(p[0], p[1]) - 1])


def phi_inv(q):
    return np.array([(1 + q[1]) * math.cos(q[0]), (1 + q[1]) * math.sin(q[0])])


for th in np.linspace(-3, 3, 13):
    assert abs(phi((math.cos(th), math.sin(th)))[1]) < 1e-12
    for s in (-0.4, 0.0, 0.3):
        assert np.allclose(phi(phi_inv((th, s))), (th, s))

RADII = [0.5, 0.75, 1.25, 1.5]
ANG = [k * math.pi / 8 for k in range(-7, 8)]
TH = np.linspace(-math.pi + 0.02, math.pi - 0.02, 200)

ALT = ("Two panels. On the left, a unit circle drawn thick inside an annulus with a polar grid of circles and rays; "
       "one ray to the left is dashed, the cut of the chart. On the right, a long rectangle with a straight grid and "
       "a thick horizontal segment through its middle, the image of the circle.")


@figure("g4-sie-slice", size=(FULL, 1.9), panels=2, ratios=(1, 2.2), share=False, alt=ALT)
def slice_chart(a, b):
    for r in RADII:
        a.circle((0, 0), r, color="muted", width=0.4)
    for t in ANG:
        a.segment((0.5 * math.cos(t), 0.5 * math.sin(t)), (1.5 * math.cos(t), 1.5 * math.sin(t)), color="muted",
                  width=0.4)
    a.segment((-0.5, 0), (-1.5, 0), color="series2", width=0.8, dash="dashed")
    a.circle((0, 0), 1.0, color="series1", width=1.3)
    a.label((math.cos(0.8), math.sin(0.8)), "S^1", pos="above right", color="series1", size="footnotesize", halo=True)
    b.view(-math.pi - 0.1, math.pi + 0.1, -0.6, 0.6)
    b.path([(-math.pi, -0.5), (math.pi, -0.5), (math.pi, 0.5), (-math.pi, 0.5)], color="muted", width=0.5,
           closed=True)
    for r in RADII[1:-1]:
        b.segment((-math.pi, r - 1), (math.pi, r - 1), color="muted", width=0.4)
    for t in ANG:
        b.segment((t, -0.5), (t, 0.5), color="muted", width=0.4)
    b.segment((-math.pi, -0.5), (-math.pi, 0.5), color="series2", width=0.8, dash="dashed")
    b.segment((math.pi, -0.5), (math.pi, 0.5), color="series2", width=0.8, dash="dashed")
    b.segment((-math.pi, 0), (math.pi, 0), color="series1", width=1.3)
    b.label((math.pi, 0), r"\theta", pos="right", size="footnotesize")
