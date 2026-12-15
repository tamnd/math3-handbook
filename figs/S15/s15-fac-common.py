"""S15, Chapter 5, fig:fac-common.

A rectangle of area 6x^2 + 9x with the side 3x, drawn with x = 1: height 3x = 3, width 2x + 3 = 5. The part
3x by 2x has the area 6x^2, the part 3x by 3 has the area 9x.
"""
from mhb.figlib import HALF, figure, style

X = 1.0
H, W1, W2 = 3 * X, 2 * X, 3.0
assert H * W1 == 6 * X ** 2 and H * W2 == 9 * X


@figure("s15-fac-common", size=(HALF, 1.4), alt="A rectangle of height 3x split by a vertical line into a left part 6x squared of width 2x and a right part 9x of width 3.")
def common(c):
    c.region([(0, 0), (W1, 0), (W1, H), (0, H)], color="accent", k=0.8, edge="ink")
    c.region([(W1, 0), (W1 + W2, 0), (W1 + W2, H), (W1, H)], color="accent", k=0.93, edge="ink")
    c.label((W1 / 2, H / 2), "6x^2", pos="center", size="footnotesize")
    c.label((W1 + W2 / 2, H / 2), "9x", pos="center", size="footnotesize")
    c.brace((-0.08, 0), (-0.08, H), "3x", size="footnotesize")
    c.brace((W1, -0.08), (0, -0.08), "2x", size="footnotesize")
    c.brace((W1 + W2, -0.08), (W1, -0.08), "3", size="footnotesize")
