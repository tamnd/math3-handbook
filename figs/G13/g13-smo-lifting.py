"""G13, Chapter 10, fig:smo-lifting. A test square and its lift.

The program checks one lift. X is x^2 + y^2 = 1 over S = Spec Q, the point is (3/5, 4/5), and T = Spec Q[eps]/(eps^2).
"""

from fractions import Fraction as Q

from mhb.figlib import figure, tint

X0, Y0 = Q(3, 5), Q(4, 5)
VX, VY = -Y0, X0
assert X0 ** 2 + Y0 ** 2 == 1 and 2 * X0 * VX + 2 * Y0 * VY == 0
ALT = ("A square of arrows. T_0 is at the top left and is drawn as a point. It has an arrow right to X and an arrow down to T. T is at "
       "the bottom left and is drawn as a point with a small arrow. It has an arrow right to S. X has an arrow down to S. A dashed "
       "arrow goes from T up to X.")


@figure("g13-smo-lifting", size=(4.0, 2.0), alt=ALT)
def lifting(c):
    w, h = 3.2, 1.9
    for (x, y), name in (((0, h), "T_0"), ((w, h), "X"), ((0, 0), "T"), ((w, 0), "S")):
        c.label((x, y), name, pos="center")
    c.arrow((0.35, h), (w - 0.3, h), width=0.8)
    c.arrow((0.35, 0), (w - 0.3, 0), width=0.8)
    c.arrow((0, h - 0.32), (0, 0.32), width=0.8)
    c.arrow((w, h - 0.32), (w, 0.32), width=0.8)
    c.arrow((0.3, 0.22), (w - 0.3, h - 0.22), color="accent", width=1.1, dash="dashed")
    c.label((w / 2, h / 2), r"\text{lift}", pos="below right", gap=3, size="footnotesize", color="accent")
    for y, vector in ((h, False), (0, True)):
        c.circle((-1.15, y), 0.45, color=None, fill=tint("accent", 0.88), layer=0)
        c.point((-1.25, y - 0.06), color="ink")
        if vector:
            c.arrow((-1.25, y - 0.06), (-0.93, y + 0.16), color="accent", width=1.1)
