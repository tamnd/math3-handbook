"""N1, Chapter 12, fig:tech-improper-singular. An improper integral at an end where f is unbounded.

The graph of 1/sqrt(x) on (0, 1]. The region over [c, 1] with c = 0.04 is shaded, and its area is 2 - 2 sqrt(c) = 1.6.
The program checks the area with a midpoint sum.
"""

import math

from mhb.figlib import WIDE, figure, style

C = 0.04


def mid(f, a, b, n=20000):
    w = (b - a) / n
    return sum(f(a + (k + 0.5) * w) for k in range(n)) * w


assert abs(mid(lambda x: 1 / math.sqrt(x), C, 1) - (2 - 2 * math.sqrt(C))) < 1e-5
assert abs(2 - 2 * math.sqrt(C) - 1.6) < 1e-12


@figure("n1-improper-singular", size=(WIDE, 2.2), aspect="auto", alt="The curve y = 1 over the square root of x for x from 0 to 1, which rises without a bound near 0. The region under it from c = 0.04 to 1 is shaded, with the area 1.6.")
def improper_singular(c):
    c.axes(0, 1.15, 0, 5.6, xlabel="x", ylabel="y", xticks=[C, 0.5, 1], xticklabels=[r"$c$", r"$0.5$", r"$1$"], yticks=[1, 2, 3, 4, 5])
    xs = [C + (1 - C) * i / 200 for i in range(201)]
    c.region([(C, 0)] + [(x, 1 / math.sqrt(x)) for x in xs] + [(1, 0)], k=0.7)
    c.function(lambda x: 1 / math.sqrt(x), 1 / 5.5**2, 1.1)
    c.segment((C, 0), (C, 5), color="ink", width=style.CONSTR)
    c.segment((1, 0), (1, 1), color="ink", width=style.CONSTR)
    c.label((0.45, 0.6), r"2 - 2\sqrt c", pos="center", size="footnotesize")
    c.label((0.25, 2), r"y = 1/\sqrt x", pos="above right", size="footnotesize")
