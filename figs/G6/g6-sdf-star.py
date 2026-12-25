"""G6, Chapter 3, fig:sdf-star. The star operator as a rotation by a right angle, in two charts.

The form omega = x dx + y dy at the eight points z = r e^{i theta}, r = 1.15 and 1.9, theta = 15, 35, 55 and 75
degrees, of the quarter plane x, y > 0. A form P dx + Q dy is drawn as the arrow (P, Q), scaled by 0.22.
(a) omega = (x, y) and star omega = (-y, x). (b) In the chart w = z^2/2 the coefficients of omega are those of the
pullback under the inverse map: omega = d|w|, so its arrow is w/|w|, and star omega is its rotation by +pi/2. The
program computes the coefficients in the chart w by the chain rule, (P - iQ)/(dw/dz), and checks both statements.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PTS = [r * cmath.exp(1j * math.radians(t)) for r in (1.15, 1.9) for t in (15, 35, 55, 75)]
S = 0.22


def in_w(z, arrow):
    """The arrow (P, Q) = P + iQ of a real form at z, in the chart w = z^2/2."""
    return (arrow.conjugate() / z).conjugate()             # 2 omega^{1,0} = (P - iQ) dz = (P - iQ)/z dw


for z in PTS:
    w = z * z / 2
    assert abs(in_w(z, z) - w / abs(w)) < 1e-12            # omega = x dx + y dy is d|w|
    assert abs(in_w(z, 1j * z) - 1j * w / abs(w)) < 1e-12  # star omega = -y dx + x dy
    assert z.real > 0 and z.imag > 0 and w.imag > 0

ALT = ("Two panels. (a) The quarter plane x, y > 0 with eight points on two quarter circles. At each point a dark "
       "arrow points away from 0 and an accent arrow is perpendicular to it, turned counterclockwise; the arrows are "
       "longer at the outer points. (b) The upper half-plane of w with the images of the points on two half circles. "
       "Again a dark arrow points away from 0 and an accent arrow is perpendicular to it, and all have one length.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-sdf-star", size=(FULL * 0.9, 2.1), panels=2, ratios=(0.72, 1.0), share=True, alt=ALT)
def plot(a, b):
    a.axes(0, 2.3, 0, 2.3, xticks=(), yticks=(), over=0.2)
    b.axes(-2.15, 2.15, 0, 2.3, xlabel="", ylabel="", xticks=(), yticks=(), over=0.2)
    a.label((0, 0), "0", pos="below left", size="footnotesize")
    b.label((0, 0), "0", pos="below", size="footnotesize")
    b.label((2.1, 0), "w = z^2/2", pos="below left", size="footnotesize")
    for z in PTS:
        w = z * z / 2
        for c, p, v in ((a, z, z), (b, w, in_w(z, z))):
            c.arrow(xy(p), xy(p + S * v), color="ink", width=1.0)
            c.arrow(xy(p), xy(p + S * 1j * v), color="accent", width=1.2)
            c.point(xy(p), r=1.4)
    e = PTS[4]
    a.label(xy(e * (1 + S)), r"\omega", pos="right", size="footnotesize")
    a.label(xy(e * (1 + S * 1j)), r"\star \omega", pos="right", size="footnotesize", color="accent")
