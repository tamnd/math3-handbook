"""G13, Chapter 3, fig:schm-variety. The curve y^2 = x^3 + x^2 of G7, and its scheme with one more point.

The curve is drawn from the parameter t with x = t^2 - 1 and y = t (t^2 - 1). The program checks the equation, and that the
parameters 1 and -1 give the same point.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint


def at(t):
    return t * t - 1, t * (t * t - 1)


MARKS = [F(-3, 2), F(-5, 4), F(-3, 4), F(-1, 2), F(0), F(1, 2), F(3, 4), F(1), F(5, 4), F(3, 2)]
for t in MARKS:
    x, y = at(t)
    assert y * y == x ** 3 + x ** 2
assert at(F(1)) == at(F(-1)) == (0, 0)
PTS = [tuple(map(float, at(-1.62 + 3.24 * i / 160))) for i in range(161)]
ETA = (0.75, 0.0)

ALT = ("Left, the curve y^2 = x^3 + x^2 with a loop and a double point at the origin, and dots for some of its points. Right, "
       "the same curve with the same dots and with a pale band along the whole curve. A hollow dot eta stands "
       "beside the curve.")


@figure("g13-schm-variety", size=(FULL, 2.3), panels=2, alt=ALT)
def variety(a, b):
    b.curve(PTS, color=tint("accent", 0.72), width=7.0)
    for c in (a, b):
        c.curve(PTS, width=1.2)
        for t in MARKS:
            c.point(tuple(map(float, at(t))), color="ink", r=1.9)
    b.point(ETA, color="accent", hollow=True, r=3.4)
    b.label(ETA, r"\eta", pos="right", color="accent", gap=6)
    a.label((0.3, -2.8), "y^2 = x^3 + x^2", pos="below", size="small")
    b.label((0.3, -2.8), r"\operatorname{Spec} k[x, y]/(y^2 - x^3 - x^2)", pos="below", size="small")
