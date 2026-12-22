"""G13, Chapter 1, fig:lrs-opening. The parabola y = x^2 with the lines y = 0 and y = 1, and the three rings.

The program computes the remainders of the powers of x modulo x^2 - c. They span a space of dimension 2 for c = 0 and for
c = 1. For c = 1 the values at 1 and -1 separate the basis 1, x.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure
from mhb.figlib.geom import rank


def power(n, c):
    """The remainder (a, b) = a + b x of x^n modulo x^2 - c."""
    a, b = F(1), F(0)
    for _ in range(n):
        a, b = c * b, a
    return [a, b]


assert rank([power(n, 0) for n in range(6)]) == 2
assert rank([power(n, 1) for n in range(6)]) == 2
assert power(1, 0) != [0, 0] and power(2, 0) == [0, 0]      # x is not 0, and its square is 0
assert rank([[F(1), F(1)], [F(1), F(-1)]]) == 2             # the values of 1 and x at the points 1 and -1

ALT = ("Left: the parabola y = x^2. The line y = 0 touches it at one point, the origin. The line y = 1 crosses it at the two "
       "points with x = 1 and x = -1. Right: the ring k[x] with two arrows down to its quotients, k[x]/(x^2) with the basis 1 "
       "and epsilon for the line y = 0, and k[x]/(x^2 - 1), which is k times k, with the basis 1 and x for the line y = 1.")


@figure("g13-lrs-opening", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.15), alt=ALT)
def opening(c, d):
    c.segment((-1.75, 1), (1.75, 1), color="muted", width=0.8)
    c.segment((-1.75, 0), (1.75, 0), color="muted", width=0.8)
    c.function(lambda x: x * x, -1.55, 1.55, color="accent")
    c.label((1.75, 0), "y = 0", pos="right", size="footnotesize")
    c.label((1.75, 1), "y = 1", pos="right", size="footnotesize")
    c.label((1.5, 2.2), "y = x^2", pos="right", size="footnotesize")
    c.point((0, 0), color="ink", r=2.0)
    c.point((-1, 1), color="ink", r=2.0)
    c.point((1, 1), color="ink", r=2.0)

    d.label((0, 2.2), "k[x]", pos="center")
    for s, line, ring, basis in ((-1, "y = 0", "k[x]/(x^2)", r"1,\ \varepsilon"),
                                 (1, "y = 1", r"k[x]/(x^2 - 1)", "1,\\ x")):
        d.arrow((s * 0.25, 1.95), (s * 0.95, 1.15), color="ink", width=0.7)
        d.label((s * 0.65, 1.6), line, pos="right" if s > 0 else "left", size="footnotesize", gap=5)
        d.label((s * 1.05, 0.85), ring, pos="center")
        d.label((s * 1.05, 0.35), basis, pos="center", color="accent")
    d.label((-1.05, -0.15), r"\varepsilon^2 = 0", pos="center", size="footnotesize")
    d.label((1.05, -0.15), r"\cong k \times k", pos="center", size="footnotesize")
