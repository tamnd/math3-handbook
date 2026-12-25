"""G4, Chapter 8, fig:dfm-pullback.

Two panels. (a) The 1-form eta, the restriction of x dy to the unit circle S^1, drawn as a band outside the circle
whose width at the angle theta is 0.5 times the value eta(T) on the unit tangent T = (-sin theta, cos theta), which
is cos^2 theta. The band is widest at (1, 0) and (-1, 0), and has width 0 at (0, 1) and (0, -1). (b) The pullback
c^* eta = cos^2 t dt by the map c(t) = (cos t, sin t) from R to S^1, as the graph of its coefficient over
[-pi/2, 5 pi/2]. The shaded part over one period [0, 2 pi] has the area pi, the integral of eta over the circle.

The program checks the coefficient of c^* eta = x(c(t)) d(y(c(t))) by a difference quotient, and the integral pi by
Simpson's rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import BACK, tint


def coef(t, h=1e-6):
    """The coefficient of c^*(x dy) at t: x(c(t)) times the derivative of y(c(t))."""
    return math.cos(t) * (math.sin(t + h) - math.sin(t - h)) / (2 * h)


for t in np.linspace(-2, 8, 41):
    assert abs(coef(t) - math.cos(t) ** 2) < 1e-8
N = 400
TS = np.linspace(0, 2 * math.pi, N + 1)
W = np.array([1] + [4 if k % 2 else 2 for k in range(1, N)] + [1])
INTEGRAL = float((2 * math.pi / N) / 3 * W @ np.array([math.cos(t) ** 2 for t in TS]))
assert abs(INTEGRAL - math.pi) < 1e-10
ALT = ("Two panels. On the left, a circle with a shaded band outside it, wide at the left and the right of the "
       "circle and thin at the top and the bottom. On the right, the graph of a wave between 0 and 1 over three "
       "periods, from minus pi over 2 to 5 pi over 2, with the part from 0 to 2 pi, two periods, shaded.")


@figure("g4-dfm-pullback", size=(FULL, 2.1), panels=2, ratios=(1, 1.8), share=False, alt=ALT)
def pullback(a, b):
    a.view(-1.75, 1.75, -1.45, 1.45)
    th = np.linspace(0, 2 * math.pi, 241)
    outer = [((1 + 0.5 * math.cos(t) ** 2) * math.cos(t), (1 + 0.5 * math.cos(t) ** 2) * math.sin(t)) for t in th]
    inner = [(math.cos(t), math.sin(t)) for t in th[::-1]]
    a.path(outer + inner, color=None, closed=True, fill=tint("series1", 0.7), layer=BACK)
    a.path(outer, color="series1", width=0.6)
    a.circle((0, 0), 1.0, color="ink", width=0.9)
    a.label((0, 0), "S^1", size="footnotesize")
    a.point((1, 0), r=1.4)
    a.label((1, 0), "(1, 0)", pos="left", gap=3.0, size="footnotesize")
    b.axes(-math.pi / 2, 5 * math.pi / 2, 0, 1.2, xlabel="t", ylabel="", xticks=(math.pi, 2 * math.pi),
           yticks=(1,), xticklabels=(r"\pi", r"2\pi"), yticklabels=("1",), halo=True)
    tt = np.linspace(0, 2 * math.pi, 241)
    b.path([(0, 0)] + [(t, math.cos(t) ** 2) for t in tt] + [(2 * math.pi, 0)], color=None, closed=True,
           fill=tint("series1", 0.7), layer=BACK)
    b.path([(t, math.cos(t) ** 2) for t in np.linspace(-math.pi / 2, 5 * math.pi / 2, 361)], color="series1",
           width=1.0)
    b.label((math.pi, 0.4), r"\pi", size="footnotesize", halo=True)
    b.label((3 * math.pi / 2, 0.85), r"\cos^2 t \, dt", size="footnotesize", halo=True)
