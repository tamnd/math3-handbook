"""F8 Chapter 7, fig:mtyp-separation. The curve y^2 = x and the points sqrt(2) and -sqrt(2) of the x-axis.

The curve is drawn as x = y^2 for -1.75 <= y <= 1.75. The program checks that the samples satisfy y^2 = x, that the
two points (sqrt(2), 2^(1/4)) and (sqrt(2), -2^(1/4)) lie on the curve, and that no sample has x < 0, so that the
vertical line over -sqrt(2) meets the curve in no point.
"""

from mhb.figlib import FULL, figure

R2 = 2 ** 0.5
R4 = 2 ** 0.25
YS = [-1.75 + 3.5 * i / 200 for i in range(201)]
CURVE = [(y * y, y) for y in YS]

assert all(abs(x - y * y) < 1e-12 and x >= 0 for x, y in CURVE)
assert abs(R4 * R4 - R2) < 1e-12 and abs(R2 * R2 - 2) < 1e-12
assert min(x for x, _ in CURVE) >= 0 > -R2

ALT = ("Coordinate axes with the curve y squared = x, a parabola that opens to the right. On the x-axis the points "
       "square root of 2 and minus square root of 2 are marked. A dashed vertical line over the square root of 2 "
       "meets the curve in two dots. The dashed vertical line over minus the square root of 2 meets nothing.")

S = 1.1


def P(x, y):
    return (S * x, S * y)


@figure("f8-mtyp-separation", size=(FULL * 0.75, 2.5), alt=ALT)
def separation(c):
    c.arrow(P(-2.3, 0), P(3.4, 0), color="ink", width=0.6)
    c.arrow(P(0, -1.95), P(0, 2.05), color="ink", width=0.6)
    c.label(P(3.4, 0), "x", pos="below", size="footnotesize")
    c.label(P(0, 2.05), "y", pos="left", size="footnotesize")
    c.curve([P(x, y) for x, y in CURVE], color="accent")
    c.label(P(1.75 ** 2, 1.75), r"y^2 = x", pos="right", size="footnotesize", gap=3)
    for x0 in (R2, -R2):
        c.segment(P(x0, -1.6), P(x0, 1.6), color="muted", width=0.5, dash="dashed")
        c.point(P(x0, 0), r=1.8)
    c.label(P(R2, 0), r"\sqrt{2}", pos="below right", size="footnotesize", gap=3)
    c.label(P(-R2, 0), r"-\sqrt{2}", pos="below left", size="footnotesize", gap=3)
    c.point(P(R2, R4), r=2.2, color="accent")
    c.point(P(R2, -R4), r=2.2, color="accent")
    c.label(P(R2, R4), r"2^{1/4}", pos="left", size="footnotesize", gap=4)
    c.label(P(R2, -R4), r"-2^{1/4}", pos="left", size="footnotesize", gap=4)
