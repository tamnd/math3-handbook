"""S19, Chapter 5, fig:uci-reference (03-uci-reference.md).

The angle 150 degrees and its reference angle 30 degrees. The point P(150) is the mirror image of P(30) in the y-axis:
P(150) = (-cos 30, sin 30).
"""
import math

from mhb.figlib import figure

from uci_draw import P, frame, sweep

p30, p150 = P(30), P(150)
assert abs(p150[0] + p30[0]) < 1e-12 and abs(p150[1] - p30[1]) < 1e-12
assert abs(p30[1] - 0.5) < 1e-12 and abs(p30[0] - math.sqrt(3) / 2) < 1e-12


@figure("s19-uci-reference", size=(3.0, 2.6), alt="The unit circle. The terminal side of 150 degrees meets the circle at P in the second quadrant, and it makes an acute angle of 30 degrees with the negative x-axis, the reference angle. The point Q of 30 degrees in the first quadrant is the mirror image of P in the y-axis, at the same height one half.")
def reference(a):
    frame(a, lim=1.3)
    a.segment((0, 0), p150, color="accent", width=1.2)
    a.segment((0, 0), p30, color="muted")
    sweep(a, 150, r=0.22)
    a.label(P(75, 0.38), "150^\\circ", color="accent", size="footnotesize")
    a.angle((0, 0), p150, (-1, 0), r=26, color="ink")
    a.label(P(166, 0.72), "30^\\circ", size="footnotesize")
    a.segment(p150, p30, color="muted", dash="dotted")
    a.point(p150, "P", pos="above left")
    a.point(p30, "Q", pos="above right", color="muted")
    a.segment(p150, (p150[0], 0), color="muted", dash="dotted")
