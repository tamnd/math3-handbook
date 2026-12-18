"""C3, Chapter 3, fig:luc-flops-memory. Flops per number moved for the three levels of the BLAS against the order
n, from prop:luc-blas-ratio.

Level 1, y <- a x + y: 2n flops on 3n numbers. Level 2, y <- A x + y: 2n^2 flops on n^2 + 3n numbers. Level 3,
C <- A B + C: 2n^3 flops on 4n^2 numbers. The program checks that level 1 is 2/3, that level 2 is below 2 for
every n up to 1000, and that level 3 is 50 at n = 100."""

import math
from fractions import Fraction

from _c3 import logaxes
from mhb.figlib import WIDE, figure


def ratios(n):
    return Fraction(2 * n, 3 * n), Fraction(2 * n * n, n * n + 3 * n), Fraction(2 * n ** 3, 4 * n * n)


assert all(ratios(n)[0] == Fraction(2, 3) and ratios(n)[1] < 2 for n in range(1, 1001))
assert ratios(100)[2] == 50

NS = [10 ** (t / 40) for t in range(121)]

ALT = ("A plot of flops per number moved against n from 1 to 1000, both on scales of powers of ten. Level 1 is a "
       "flat grey line at 2/3. Level 2 is a grey curve that rises from 1/2 at n = 1 and levels off just below 2. "
       "Level 3 is an accent line that rises with slope 1 from 1/2 at n = 1 to 500 at n = 1000, and passes 50 at "
       "n = 100.")


@figure("c3-luc-flops-memory", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def flops_memory(c):
    logaxes(c, 0, 3, -1, 3, xlabel="n", ylabel=r"\text{flops per number}", over=0.15)
    for lev, col in ((0, "muted"), (1, "muted"), (2, "accent")):
        pts = [(math.log10(n), math.log10((2 / 3, 2 * n / (n + 3), n / 2)[lev])) for n in NS]
        c.curve(pts, color=col, width=1.0)
    c.label((2.6, math.log10(2 / 3)), "level 1", pos="below", math=False, size="footnotesize", color="muted",
            gap=3)
    c.label((2.6, math.log10(2)), "level 2", pos="above", math=False, size="footnotesize", color="muted", gap=3)
    c.label((1.5, math.log10(10 ** 1.5 / 2)), "level 3", pos="above left", math=False, size="footnotesize",
            color="accent", gap=3)
    c.point((2, math.log10(50)), r=1.8, color="accent")
    c.label((2, math.log10(50)), "50", pos="below right", size="footnotesize", gap=3)
