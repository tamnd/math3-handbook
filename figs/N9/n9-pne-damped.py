"""N9, Chapter 8, fig:pne-damped. The decay rate of the energy of a damped string against the damping a.

A mode with the eigenvalue k has the factors exp(s t) with s^2 + a s + k = 0. The energy decays with the rate
-2 max Re s, which is a for a^2 <= 4k and a - sqrt(a^2 - 4k) above. The program finds the rate from the roots,
checks the formula, and checks that the first mode has its largest rate 2 pi at a = 2 pi, and that the second is never
slower.
"""

import cmath
import math

from mhb.figlib import WIDE, figure

FIRST, SECOND = math.pi ** 2, 4 * math.pi ** 2


def rate(a, k):
    return a if a * a <= 4 * k else a - math.sqrt(a * a - 4 * k)


for k in (FIRST, SECOND):
    for a in (1, 5, 6.1, 7, 12.4, 13, 20):
        root = cmath.sqrt(a * a - 4 * k)
        assert abs(-2 * max(((-a + s * root) / 2).real for s in (-1, 1)) - rate(a, k)) < 1e-12
critical = 2 * math.pi
assert all(rate(j / 50, FIRST) <= rate(critical, FIRST) + 1e-12 for j in range(1001))
assert all(rate(j / 50, FIRST) <= rate(j / 50, SECOND) + 1e-12 for j in range(1001))
assert abs(rate(critical, FIRST) - critical) < 1e-12 and abs(rate(20, FIRST) - 1.013) < 5e-4

ALT = ("A graph over the damping a from 0 to 20. The curve of the first mode rises as a straight line to the peak 2 pi "
       "at a = 2 pi, drops steeply, and is close to 1 at a = 20. A thin curve for the second mode follows the same "
       "line, goes on to the peak 4 pi at a = 4 pi, and then drops, always above the first curve.")


@figure("n9-pne-damped", size=(WIDE * 0.95, 2.4), aspect="auto", alt=ALT)
def damped(c):
    pi = math.pi
    c.axes(0, 20, 0, 13.4, xlabel="a", ylabel="", xticks=[2 * pi, 4 * pi, 20], xticklabels=[r"2\pi", r"4\pi", "20"],
           yticks=[2 * pi, 4 * pi], yticklabels=[r"2\pi", r"4\pi"], over=0.7)
    c.helper((0, 2 * pi), (2 * pi, 2 * pi))
    c.helper((2 * pi, 0), (2 * pi, 2 * pi))
    for k, peak, col, w in ((SECOND, 4 * pi, "muted", 0.7), (FIRST, 2 * pi, "series1", 1.4)):
        ends = [peak + (20 - peak) * (j / 300) ** 2 for j in range(301)]
        c.path([(0, 0), (peak, peak)] + [(a, rate(a, k)) for a in ends], color=col, width=w)
    c.point((2 * pi, 2 * pi), color="series1", r=2)
    c.label((9.5, rate(9.5, FIRST)), "first mode", pos="above right", size="footnotesize", color="series1", gap=3,
            math=False)
    c.label((14.5, rate(14.5, SECOND)), "second mode", pos="above right", size="footnotesize", color="muted", gap=3,
            math=False)
