"""N6, Chapter 5, fig:lint-parts. A function, its positive part and its negative part.

f(x) = cos x + 0.4 on [0, 2 pi]. The positive part is shaded in one series colour and the negative part in another.
The program checks f = f+ - f- and |f| = f+ + f- on a grid, and that f changes sign exactly twice, at
arccos(-0.4) and 2 pi - arccos(-0.4).
"""

import math

from mhb.figlib import FULL, figure

T = 2 * math.pi


def f(x):
    return math.cos(x) + 0.4


def fp(x):
    return max(f(x), 0.0)


def fm(x):
    return max(-f(x), 0.0)


R1 = math.acos(-0.4)
R2 = T - R1
GRID = [T * i / 4000 for i in range(4001)]
for x in GRID:
    assert abs(f(x) - (fp(x) - fm(x))) < 1e-12 and abs(abs(f(x)) - (fp(x) + fm(x))) < 1e-12
assert sum(1 for a, b in zip(GRID, GRID[1:]) if f(a) * f(b) < 0) == 2


def under(g, a, b, n=120):
    return [(a, 0.0)] + [(a + (b - a) * i / n, g(a + (b - a) * i / n)) for i in range(n + 1)] + [(b, 0.0)]


ALT = ("Three panels. Left: a cosine wave shifted up by 0.4 over the interval from 0 to 2 pi. The parts above the "
       "axis are shaded in one colour and the part below in another. Middle: the positive part, equal to the wave "
       "where it is above the axis and zero elsewhere. Right: the negative part, the part below the axis turned up.")


@figure("n6-lint-parts", size=(FULL * 0.95, 1.7), panels=3, aspect="auto", alt=ALT)
def parts(a, b, c):
    for p in (a, b, c):
        p.axes(0, T + 0.2, -0.8, 1.5, xlabel="x", ylabel="", xticks=[math.pi, T], xticklabels=[r"\pi", r"2\pi"],
               yticks=[-0.6, 1], over=0.2)
    for g, lo, hi, col in ((f, 0, R1, "series1"), (f, R2, T, "series1"), (f, R1, R2, "series2")):
        a.region(under(g, lo, hi), color=col, k=0.6)
    a.function(f, 0, T, n=200, color="ink", width=1.1)
    b.region(under(fp, 0, R1), color="series1", k=0.6)
    b.region(under(fp, R2, T), color="series1", k=0.6)
    b.function(fp, 0, T, n=400, color="series1", width=1.1)
    c.region(under(fm, R1, R2), color="series2", k=0.6)
    c.function(fm, 0, T, n=400, color="series2", width=1.1)
    a.caption = "$f$"
    b.caption = "$f^+$"
    c.caption = "$f^-$"
