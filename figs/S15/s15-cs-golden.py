"""S15, Chapter 7, fig:cs-golden (04-cs-solving.md).

A golden rectangle of x by 1 (x = (1 + sqrt 5)/2, scale L = 2.2): the square 1 by 1 on the left (accent), the
rectangle (x - 1) by 1 on the right (light), and inside it the next square of side x - 1 (dashed) at its top.
"""
from math import sqrt

from mhb.figlib import HALF, figure

G = (1 + sqrt(5)) / 2
L = 2.2
assert abs(G * G - G - 1) < 1e-12 and abs(1 / (G - 1) - G) < 1e-12
W, H, R = G * L, L, (G - 1) * L


def rect(c, x0, y0, x1, y1, k):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge="ink")


@figure("s15-cs-golden", size=(HALF, 2.0), alt="A wide rectangle of length x and height 1. A square of side 1 is shaded on its left. The strip on the right, of width x minus 1 and height 1, is lighter; a dashed square of side x minus 1 is marked at its top.")
def golden(c):
    rect(c, 0, 0, H, H, 0.8)
    rect(c, H, 0, W, H, 0.93)
    c.path([(H, H - R), (W, H - R)], color="muted", dash="dashed")
    c.label((H / 2, H / 2), "1 \\times 1", pos="center", size="footnotesize")
    c.brace((H, -0.06), (0, -0.06), "1", size="footnotesize")
    c.brace((W, -0.06), (H, -0.06), "x - 1", size="footnotesize")
    c.brace((0, H + 0.06), (W, H + 0.06), "x", size="footnotesize")
    c.brace((-0.06, 0), (-0.06, H), "1", size="footnotesize")
