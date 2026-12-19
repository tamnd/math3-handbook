"""N1, Chapter 16, fig:elem-unit-circle. The point (cos t, sin t) runs once round the unit circle as t runs over [0, 2 pi).

The marked points are (cos t, sin t) for t = k pi/6, k = 0, ..., 11, and the angle t = 1 is drawn with its point
(cos 1, sin 1) = (0.5403, 0.8415) and the two legs of the right triangle. The method: the program computes cos and
sin from their series, checks cos^2 + sin^2 = 1 at every marked point, checks the twelve points are distinct, and
checks the values at t = 1 given in the text.
"""

import math

from mhb.figlib import HALF, figure, style


def sin_s(x, terms=30):
    s, t = 0.0, x
    for n in range(terms):
        s += t
        t *= -x * x / ((2 * n + 2) * (2 * n + 3))
    return s


def cos_s(x, terms=30):
    s, t = 0.0, 1.0
    for n in range(terms):
        s += t
        t *= -x * x / ((2 * n + 1) * (2 * n + 2))
    return s


PTS = [(cos_s(k * math.pi / 6), sin_s(k * math.pi / 6)) for k in range(12)]
for x, y in PTS:
    assert abs(x * x + y * y - 1) < 1e-14
assert len({(round(x, 9), round(y, 9)) for x, y in PTS}) == 12
C1, S1 = cos_s(1.0), sin_s(1.0)
assert abs(C1 - 0.5403023059) < 1e-10 and abs(S1 - 0.8414709848) < 1e-10

ALT = ("The unit circle with twelve equally spaced points at the angles k pi/6. The point (cos 1, sin 1) is "
       "joined to the origin; a vertical segment drops from it to the x-axis at cos 1, so the horizontal leg has "
       "length cos 1 and the vertical leg length sin 1.")


@figure("n1-unit-circle", size=(HALF, 2.6), alt=ALT)
def unit_circle(c):
    c.axes(-1.25, 1.25, -1.25, 1.25, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-1, 1],
           xticklabels=["", ""], yticklabels=["", ""])
    for p, pos in (((-1, 0), "below left"), ((1, 0), "below right"), ((0, -1), "below left"), ((0, 1), "above left")):
        c.label(p, str(p[0] + p[1]), pos=pos, size="footnotesize", gap=2.6)
    c.circle((0, 0), 1, color="ink", width=style.VECTOR)
    for p in PTS:
        c.point(p, r=1.2)
    c.arc((0, 0), 0.25, 0, math.degrees(1.0), color="ink", width=style.CTRL)
    c.label((0.29 * math.cos(0.5), 0.29 * math.sin(0.5)), "1", pos="right", size="footnotesize")
    c.segment((0, 0), (C1, S1), color="accent", width=style.VECTOR)
    c.segment((C1, 0), (C1, S1), color="accent", width=style.CTRL, dash="dashed")
    c.point((C1, S1), color="accent", r=1.7)
    c.label((C1, S1), r"(\cos 1, \sin 1)", pos="above right", color="accent", size="footnotesize")
