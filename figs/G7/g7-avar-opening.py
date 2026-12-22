"""G7, Chapter 1, fig:avar-opening. The nodal cubic y^2 = x^3 + x^2 with the values of t beside its points.

The map is t -> (t^2 - 1, t^3 - t). The program checks with exact fractions that each dot lies on the curve and that
only t = 1 and t = -1 give the same point.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure

phi = lambda t: (t * t - 1, t ** 3 - t)
TS = [F(k, 2) for k in range(-4, 5)]
for t in TS:
    x, y = phi(t)
    assert y * y == x ** 3 + x * x
assert [(s, t) for s in TS for t in TS if s < t and phi(s) == phi(t)] == [(F(-1), F(1))]

ALT = ("The curve y^2 = x^3 + x^2: a loop over x from -1 to 0, a crossing at the origin, and two arms that go up and down "
       "to the right. Dots carry their values of t: 0 at (-1, 0), 1/2 below and -1/2 above on the loop, the two values 1 "
       "and -1 at the origin, 3/2 and 2 on the upper arm, and -3/2 and -2 on the lower arm.")

LAB = {F(-2): (r"t = -2", "above right"), F(-3, 2): (r"-\tfrac32", "below left"), F(-1, 2): (r"-\tfrac12", "above"),
       F(0): ("0", "above left"), F(1, 2): (r"\tfrac12", "below"), F(3, 2): (r"\tfrac32", "above left"), F(2): ("t = 2", "below right")}


@figure("g7-avar-opening", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-1.7, 4.3, -7.4, 7.4, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[-6, 6], zero="", over=0.2)
    c.curve([phi(-2.12 + 4.24 * i / 400) for i in range(401)], color="accent")
    for t, (name, pos) in LAB.items():
        c.point(tuple(map(float, phi(t))), name, pos=pos, color="ink", size="footnotesize")
    c.point((0, 0), color="ink")
    c.segment((-0.05, -0.45), (-0.3, -2.9), color="muted", width=0.5)
    c.label((-0.12, -3.0), r"t = 1,\; t = -1", pos="below left", size="footnotesize")
