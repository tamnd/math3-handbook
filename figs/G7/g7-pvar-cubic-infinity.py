"""G7, Chapter 2, fig:pvar-cubic-infinity. The curve y z^2 = x^3 in the pieces z = 1 and y = 1.

The point [t : t^3 : 1] is (t, t^3) in the first piece and (t^-2, t^-3) in the second. The program checks with exact
fractions that these points lie on y = x^3 and on z^2 = x^3.
"""

from fractions import Fraction as F

import numpy as np

from mhb.figlib import FULL, figure

TS = [F(k, 2) for k in (-4, -3, -2, 2, 3, 4)]
for t in TS:
    x, y, z = t, t ** 3, F(1)
    assert y * z * z == x ** 3
    p, q = x / y, z / y
    assert (p, q) == (t ** -2, t ** -3) and q * q == p ** 3

NAME = {F(-2): "-2", F(-3, 2): r"-\tfrac32", F(-1): "-1", F(1): "1", F(3, 2): r"\tfrac32", F(2): "2"}
ALT = ("Two pictures of one curve. Left, the piece z = 1: the graph of y = x^3 with dots at t = -2, -3/2, -1, 1, 3/2, 2. "
       "Right, the piece y = 1: the curve z^2 = x^3, with two arms that meet in a sharp point, a cusp, at the origin. The "
       "same six values of t mark dots on the right. The dots with large t are near the cusp.")


@figure("g7-pvar-cubic-infinity", size=(5.0, 2.5), panels=2, aspect="auto", share=False, alt=ALT)
def cubic(cs):
    a, b = cs
    a.axes(-2.5, 2.7, -9, 9.6, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[-8, 8], zero="", over=0.2)
    a.function(lambda x: x ** 3, -2.08, 2.08, color="accent")
    b.axes(0, 1.35, -1.45, 1.55, xlabel="x", ylabel="z", xticks=[1], yticks=[-1, 1], zero="", over=0.08)
    for s in (1, -1):
        b.curve([(w * w, s * w ** 3) for w in np.linspace(0, 1.12, 80)], color="accent")
    for t in TS:
        up = t > 0
        a.point((float(t), float(t ** 3)), NAME[t], pos="right" if up else "below right" if t == -1 else "left", size="footnotesize")
        b.point((float(t ** -2), float(t ** -3)), NAME[t], pos="above left" if up else "below left",
                size="footnotesize")
    b.point((0, 0), "[0 : 1 : 0]", pos="left", hollow=True, size="footnotesize")
    a.label((0, -9), "z = 1", pos="below", gap=5)
    b.label((0.55, -1.45), "y = 1", pos="below", gap=5)
