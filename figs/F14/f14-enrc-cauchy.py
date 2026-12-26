"""F14, Chapter 7, fig:enrc-cauchy. The adjoint pair f(x) = g(x) = |x - sqrt 2| on the rational numbers.

The program checks with exact fractions that no point of the picture is at the gap, and that f(1.41) < 0.0045.
"""

from fractions import Fraction as Q
from math import sqrt

from mhb.figlib import FULL, figure

R = sqrt(2)
NAMED = [Q(1), Q(3, 2), Q(7, 5), Q(71, 50), Q(141, 100)]
MORE = sorted({Q(p, q) for q in range(1, 18) for p in range(q, 2 * q + 1) if Q(p, q) <= Q(9, 5)} - set(NAMED))
assert all(x * x != 2 for x in NAMED + MORE)
assert Q(141, 100) ** 2 < 2 < (Q(141, 100) + Q(45, 10000)) ** 2
NEAR = sorted({Q(p, q) for q in range(20, 180) for p in range(q, 2 * q) if Q(7, 5) <= Q(p, q) <= Q(143, 100)
               and q % 10 != 0} - set(NAMED))[::12]
assert all(x * x != 2 for x in NEAR)

ALT = ("Two plots of dots. Left: x from 1 to 1.8. The dots lie on two straight lines that fall and rise and would meet "
       "on the axis at the square root of 2, where there is a ring and no dot. The dots at 1 and 1.5 have labels. "
       "Right: the part from 1.4 to 1.43, enlarged, with labels at 1.4, 1.41 and 1.42. The dot at 1.41 is the closest "
       "of the three to the ring.")


def draw(c, x0, x1, top, dots, names, ticks):
    s = x1 - x0
    c.path([(x0 - 0.04 * s, 0), (x1 + 0.06 * s, 0)], color="ink", width=0.5, arrow="->")
    for x in ticks:
        c.tick((float(x), 0), (0, 1))
        c.label((float(x), 0), f"{float(x):g}", pos="below", size="scriptsize", gap=4)
    for x in dots:
        c.point((float(x), abs(float(x) - R)), color="muted", r=1.0)
    for x, pos in names:
        c.point((float(x), abs(float(x) - R)), color="accent", r=2.2)
        if pos:
            c.label((float(x), abs(float(x) - R)), f"{float(x):g}", pos=pos, size="footnotesize", color="accent", gap=5)
    c.point((R, 0), hollow=True, r=2.6)
    c.label((R, 0), r"\sqrt 2", pos="below", size="footnotesize", gap=6)


@figure("f14-enrc-cauchy", size=(FULL, 1.95), panels=2, alt=ALT)
def cauchy(a, b):
    draw(a, 1.0, 1.8, 0.45, MORE, [(Q(1), "right"), (Q(3, 2), "right"), (Q(7, 5), None), (Q(71, 50), None),
                                   (Q(141, 100), None)], (1, Q(9, 5)))
    a.caption = "the pair at the root of 2"
    draw(b, 1.4, 1.43, 0.016, NEAR, [(Q(7, 5), "right"), (Q(141, 100), "above"), (Q(71, 50), "right")],
         (Q(7, 5), Q(143, 100)))
    b.caption = "enlarged"
