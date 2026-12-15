"""S13, Chapter 2, fig:dph-unequal. Ages of 40 visitors to a museum with unequal intervals. (a) Bars drawn with
the frequency as height: the wide last interval looks too important. (b) Bars drawn so that each area is the
frequency: the height is the frequency for each year of age."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13 import histogram, plane

EDGES = [0, 10, 20, 30, 60]
COUNTS = [8, 10, 7, 15]


@figure("s13-dph-unequal", size=(FULL, 2.2), alt="Two pictures of the same 40 ages, in the intervals 0 to 10, 10 to 20, 20 to 30 and 30 to 60 years. (a) The heights are the frequencies 8, 10, 7 and 15, and the last bar, three times as wide, looks like the largest part by far. (b) The heights are the frequencies divided by the widths: 0.8, 1, 0.7 and 0.5 visitors for each year, so each area is the frequency.")
def unequal(c):
    assert sum(COUNTS) == 40
    P = plane(c, 0, 60, 0, 16, ux=0.04, uy=0.1, xstep=10, ystep=2, xevery=1, yevery=2, names=("age", "visitors"))
    histogram(c, P, EDGES, COUNTS, labels=True)
    c.text(P((30, -5.5)), "(a) height = frequency", pos="below", size="footnotesize")
    dens = [Fraction(n, b - a) for n, a, b in zip(COUNTS, EDGES, EDGES[1:])]
    assert all(d * (b - a) == n for d, n, a, b in zip(dens, COUNTS, EDGES, EDGES[1:]))
    Q = plane(c, 0, 60, 0, Fraction(6, 5), ux=0.04, uy=1.33, xstep=10, ystep=Fraction(1, 5), xevery=1, yevery=1,
              names=("age", "per year"), at=(3.0, 0))
    histogram(c, Q, EDGES, dens, labels=True)
    c.text(Q((30, -0.41)), "(b) area = frequency", pos="below", size="footnotesize")
