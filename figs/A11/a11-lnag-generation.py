"""A11, Chapter 2, fig:lnag-generation. Two curves through e whose product fills the group G = G_a^2.

The group is the plane with the addition. Y_1 = {(s, 0)} is a line and Y_2 = {(t, t^3)} is a cubic curve, both
through e = (0, 0). The program checks that every point (x, y) is (s, 0) + (t, t^3) with t the real cube root of y and
s = x - t, so Y_1 + Y_2 = G. It draws the translates Y_1 + (t, t^3) for some t: they are the lines y = t^3.
"""

import math

from mhb.figlib import FULL, figure


def cbrt(y):
    return math.copysign(abs(y) ** (1 / 3), y)


for x in (-1.5, 0.0, 0.7, 2.0):
    for y in (-1.2, -0.1, 0.0, 0.5, 1.3):
        t = cbrt(y)
        s = x - t
        assert math.isclose(s + t, x) and math.isclose(t ** 3, y, abs_tol=1e-12)

TS = [-1.1, -0.9, -0.7, 0.7, 0.9, 1.1]

ALT = ("The plane. A coloured cubic curve Y_2 and a thick horizontal line Y_1 pass through the origin e. "
       "Thin grey horizontal lines through six points of the cubic are translates of Y_1; together such lines fill "
       "the plane, labelled Y_1 + Y_2 = G.")

X0, X1 = -2.0, 2.0


@figure("a11-lnag-generation", size=(FULL * 0.6, 2.2), alt=ALT)
def generation(c):
    for t in TS:
        c.segment((X0, t ** 3), (X1, t ** 3), color="muted", width=0.5)
        c.point((t, t ** 3), r=1.4, color="accent")
    c.segment((X0, 0.0), (X1, 0.0), width=1.2)
    c.curve([(t, t ** 3) for t in [-1.18 + 0.02 * i for i in range(119)]])
    c.point((0.0, 0.0), r=2.0)
    c.label((0.0, 0.0), "e", pos="below right", gap=4, halo=True)
    c.label((X1, 0.0), "Y_1", pos="right")
    c.label((1.18, 1.18 ** 3), "Y_2", pos="right", color="accent")
    c.label((-1.35, 0.95), r"Y_1 + Y_2 = G", pos="center", halo=True)
