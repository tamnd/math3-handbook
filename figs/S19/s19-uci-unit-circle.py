"""S19, Chapter 5, fig:uci-unit-circle (02-uci-unit-circle.md).

The unit circle and the point P(theta) = (cos theta, sin theta) for theta = 140 degrees, with its coordinates marked on
the axes.
"""
import math

from mhb.figlib import figure

from uci_draw import P, frame, sweep

T = 140
x, y = P(T)
assert abs(x * x + y * y - 1) < 1e-12 and x < 0 < y


@figure("s19-uci-unit-circle", size=(3.0, 3.0), alt="The unit circle with centre O. The terminal side of an angle of 140 degrees meets the circle at the point P in the second quadrant. A dotted line drops from P to the x-axis at the point cos theta, which is negative, and another dotted line goes from P to the y-axis at sin theta, which is positive.")
def unit_circle(a):
    frame(a)
    a.segment((0, 0), (x, y), color="accent", width=1.2)
    sweep(a, T, r=0.25)
    a.label(P(105, 0.42), "\\theta", color="accent", size="footnotesize")
    a.segment((x, y), (x, 0), color="muted", dash="dotted")
    a.segment((x, y), (0, y), color="muted", dash="dotted")
    a.point((x, y), "P(\\theta)", pos="above left")
    a.point((x, 0), "\\cos\\theta", pos="below", size="footnotesize")
    a.point((0, y), "\\sin\\theta", pos="right", size="footnotesize")
    a.label((0, 0), "O", pos="below right", size="footnotesize")
