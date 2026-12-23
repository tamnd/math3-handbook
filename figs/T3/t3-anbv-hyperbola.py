"""T3, Chapter 11, fig:anbv-hyperbola. The pairs (d, m) with dm = p - 1 for the primes p <= 200, coordinates up to 60.

The program checks that the pairs with d < m are half of all pairs but those with d = m."""

from math import sqrt

from _anpt import primes
from mhb.figlib import FULL, figure

X, TOP, LEFT = 200, 60, 10
PAIRS = [(d, (p - 1) // d) for p in primes(X) for d in range(1, p) if (p - 1) % d == 0]
SQUARES = [p for p in PAIRS if p[0] == p[1]]
assert 2 * sum(d < m for d, m in PAIRS) + len(SQUARES) == len(PAIRS)
STRIP = [(d, m) for d, m in PAIRS if LEFT <= d < m and d * d < X]
SEEN = [p for p in PAIRS if max(p) <= TOP]
print(len(PAIRS), len(SQUARES), len(STRIP), len(SEEN))
ALT = ("Dots at integer points (d, m) under a hyperbola, both coordinates up to 60, symmetric about the dashed line d = m. A small "
       "shaded strip with d from 10 to 14 lies above the line d = m and under the curve. It contains %d of the dots." % len(STRIP))


@figure("t3-anbv-hyperbola", size=(FULL * 0.75, 3.4), aspect="auto", alt=ALT)
def hyperbola(c):
    curve = [(X - 1) / TOP * (TOP * TOP / (X - 1)) ** (i / 120) for i in range(121)]
    root = sqrt(X - 1)
    arc = [LEFT - 0.4 + (root - LEFT + 0.4) * i / 20 for i in range(21)]
    c.region([(LEFT - 0.4, LEFT - 0.4)] + [(d, (X - 1) / d) for d in arc], color="series1", k=0.8)
    c.axes(0, TOP, 0, TOP, xlabel="d", ylabel="m", xticks=[10, 20, 30, 40, 50, 60], yticks=[10, 20, 30, 40, 50, 60], origin=(0, 0),
           over=2, zero="0")
    c.curve([(d, (X - 1) / d) for d in curve], color="series1", width=0.9)
    c.curve([(0, 0), (40, 40)], color="muted", dash="dashed", width=0.7)
    for d, m in SEEN:
        c.point((d, m), color="ink", r=1.1)
    c.label((40, 40), "d = m", pos="above right", size="small", gap=2)
    c.label((24, (X - 1) / 24), "dm = x - 1", pos="above right", size="small", color="series1", gap=6)
