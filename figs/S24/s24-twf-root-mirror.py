"""S24, Chapter 1, fig:twf-root-mirror (01-twf-powers.md).

The right half of the parabola y = x^2 (x >= 0) and the graph of y = sqrt x are mirror images in the dashed line
y = x. The point (1.5, 2.25) on the parabola and the point (2.25, 1.5) on the root graph are joined by a thin
segment that the mirror line cuts at a right angle, in its middle.
"""
import math

from mhb.figlib import HALF, figure

p, q = (1.5, 2.25), (2.25, 1.5)
assert p[0] ** 2 == p[1] and math.isclose(math.sqrt(q[0]), q[1])
mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
assert mid[0] == mid[1]

ALT = ("The right half of the parabola y = x squared, drawn in black, and the curve y = square root of x, drawn in "
       "colour, both starting at the origin and meeting again at (1, 1). The dashed line y = x lies between them. A "
       "short segment joins the point (1.5, 2.25) on the parabola to the point (2.25, 1.5) on the root curve; the "
       "dashed line cuts it in the middle at a right angle.")


@figure("s24-twf-root-mirror", size=(HALF, 2.6), alt=ALT)
def mirror(c):
    c.view(-0.4, 3.6, -0.4, 3.6)
    c.axes(0, 3.1, 0, 3.1, xticks=[1, 2, 3], yticks=[1, 2, 3])
    c.segment((0, 0), (3.1, 3.1), color="muted", dash="dashed", width=0.5)
    c.function(lambda x: x * x, 0, 1.76, color="ink", width=1.0)
    c.function(math.sqrt, 0, 3.1, n=300, color="accent")
    c.segment(p, q, color="muted", width=0.5)
    c.right_angle(mid, q, (3, 3))
    c.point(p)
    c.point(q, color="accent")
    c.label((1.7, 2.9), "y = x^2", pos="left", size="footnotesize")
    c.label((3.1, math.sqrt(3.1)), r"y = \sqrt{x}", pos="below", size="footnotesize", color="accent")
    c.label((3.1, 3.1), "y = x", pos="right", size="footnotesize", color="muted")
