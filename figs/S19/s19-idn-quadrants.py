"""S19, Chapter 8, fig:idn-quadrants (02-idn-one-value.md).

(a) The two points of the unit circle with the height 3/5: (4/5, 3/5) and (-4/5, 3/5).
(b) The line y = 2x meets the unit circle at (1/sqrt5, 2/sqrt5) and (-1/sqrt5, -2/sqrt5): the angles with tan t = 2.
"""
import math

from mhb.figlib import figure

from uci_draw import frame

A, B = (0.8, 0.6), (-0.8, 0.6)
for p in (A, B):
    assert abs(p[0] ** 2 + p[1] ** 2 - 1) < 1e-12
r = 1 / math.sqrt(5)
C, D = (r, 2 * r), (-r, -2 * r)
assert abs(C[0] ** 2 + C[1] ** 2 - 1) < 1e-12 and abs(C[1] / C[0] - 2) < 1e-12


@figure("s19-idn-quadrants", size=(5.0, 2.5), panels=2, alt="Two panels with the unit circle. Left: the horizontal line y = 3/5 meets the circle at two points, (4/5, 3/5) in the first quadrant and (-4/5, 3/5) in the second quadrant. Right: the line y = 2x through the origin meets the circle at two points, one in the first quadrant and one in the third quadrant.")
def quadrants(a, b):
    frame(a)
    a.segment((-1.3, 0.6), (1.3, 0.6), color="muted", dash="dashed")
    a.point(A, "\\left(\\frac45, \\frac35\\right)", pos="above right", size="scriptsize", color="accent")
    a.point(B, "\\left(-\\frac45, \\frac35\\right)", pos="above left", size="scriptsize", color="accent")
    a.segment((0, 0), A, color="ink")
    a.segment((0, 0), B, color="ink")
    frame(b)
    b.segment((-0.65, -1.3), (0.65, 1.3), color="muted", dash="dashed")
    b.label((0.62, 1.25), "y = 2x", pos="right", size="scriptsize")
    b.point(C, color="accent")
    b.point(D, color="accent")
    # set a little to the right of C, clear of the circle that falls away below it
    b.label((C[0] + 0.28, C[1]), "\\left(\\tfrac{1}{\\sqrt5}, \\tfrac{2}{\\sqrt5}\\right)", pos="right", size="scriptsize", color="accent")
    # set a little to the left of D and lower, clear of the line that goes on below D
    b.label((D[0] - 0.12, D[1] - 0.06), "\\left(-\\tfrac{1}{\\sqrt5}, -\\tfrac{2}{\\sqrt5}\\right)", pos="left", size="scriptsize", color="accent")
