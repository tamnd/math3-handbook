"""A6, Chapter 7, fig:injf-divisible. The four solutions of 4y = 1/2 in Q/Z on the circle.

The element x is drawn at the angle 360 x degrees. The solutions 1/8, 3/8, 5/8 and 7/8 are in the accent colour, a
quarter turn apart, and a grey arrow goes from each to 1/2, where multiplication by 4 sends it. The program finds the
solutions among the multiples of 1/32 by brute force.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

SOL = [x for x in (Fr(a, 32) for a in range(32)) if (4 * x) % 1 == Fr(1, 2)]
assert SOL == [Fr(1, 8), Fr(3, 8), Fr(5, 8), Fr(7, 8)]
assert all((SOL[i + 1] - SOL[i]) == Fr(1, 4) for i in range(3))

ALT = ("A circle with the point 0 on the right and the point one half on the left, in black. Four points in the "
       "accent colour, 1 over 8, 3 over 8, 5 over 8 and 7 over 8, sit at the diagonal positions. A grey arrow goes "
       "from each of them to one half. A label reads 4 y equals one half.")


def pos(x, r=1.0):
    t = 2 * math.pi * float(x)
    return (r * math.cos(t), r * math.sin(t))


@figure("a6-injf-divisible", size=(FULL, 2.4), alt=ALT)
def divisible(c):
    c.circle((0, 0), 1.0, color="muted", width=0.6)
    c.point(pos(0), r=1.8)
    c.label(pos(0), "0", pos="right", size="footnotesize")
    c.point(pos(Fr(1, 2)), r=2.2)
    c.label(pos(Fr(1, 2)), r"\tfrac12", pos="left", size="footnotesize")
    for x in SOL:
        p = pos(x)
        q = pos(Fr(1, 2), 0.93)
        c.arrow((0.9 * p[0], 0.9 * p[1]), q, color="muted", width=0.6)
        c.point(p, color="accent", r=2.0)
        c.label(p, rf"\tfrac{{{x.numerator}}}{{8}}", pos=math.degrees(2 * math.pi * float(x)),
                size="footnotesize", color="accent")
    c.label((0.0, -1.35), r"4y = \tfrac12", pos="center", size="footnotesize")
