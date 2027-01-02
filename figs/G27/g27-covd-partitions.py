"""G27, Chapter 4, fig:covd-partitions. Partitions in the square and in the interval.

(a) In [0, 1]^2 the curve L_1: x = 1/2 + 0.1 sin(3 pi y) separates the left side A_1 from the right side B_1, and the
curve L_2: y = 1/2 + 0.1 sin(2 pi x + 1) separates the bottom A_2 from the top B_2. The program checks that each curve
stays inside the open square, so that it is a partition between the two sides, and finds by bisection the point
where the curves meet. (b) In [0, 1] the point L = {1/2} is a partition between A = {0} and B = {1}: the complement
is the union of [0, 1/2) and (1/2, 1].
"""

import math

from mhb.figlib import FULL, figure


def f1(y):
    return 0.5 + 0.1 * math.sin(3 * math.pi * y)


def f2(x):
    return 0.5 + 0.1 * math.sin(2 * math.pi * x + 1)


SAMPLES = [k / 400 for k in range(401)]
assert all(0 < f1(t) < 1 and 0 < f2(t) < 1 for t in SAMPLES)


def h(y):
    return f2(f1(y)) - y


lo, hi = 0.0, 1.0
assert h(lo) > 0 > h(hi)
for _ in range(60):
    mid = (lo + hi) / 2
    if h(mid) > 0:
        lo = mid
    else:
        hi = mid
MEET = (f1(lo), lo)
assert abs(f2(MEET[0]) - MEET[1]) < 1e-9

ALT = ("Two panels. (a) A square. Its left and right sides are drawn thick in one colour, its bottom and top sides "
       "thick in a second colour. A wavy curve runs from the bottom to the top and separates the left side from the "
       "right side; a second wavy curve runs from the left to the right and separates the bottom from the top. A dot "
       "marks the point where the two curves cross. (b) A segment from 0 to 1. The half from 0 to one half is in one "
       "colour, the other half in a second colour, and a dot at one half marks the partition L.")


@figure("g27-covd-partitions", size=(FULL * 0.9, 1.7), panels=2, alt=ALT)
def plot(a, b):
    a.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.6, closed=True)
    a.segment((0, 0), (0, 1), color="series1", width=2.0)
    a.segment((1, 0), (1, 1), color="series1", width=2.0)
    a.segment((0, 0), (1, 0), color="series2", width=2.0)
    a.segment((0, 1), (1, 1), color="series2", width=2.0)
    a.label((0, 0.5), "A_1", pos="left", size="scriptsize")
    a.label((1, 0.5), "B_1", pos="right", size="scriptsize")
    a.label((0.5, 0), "A_2", pos="below", size="scriptsize")
    a.label((0.5, 1), "B_2", pos="above", size="scriptsize")
    a.curve([(f1(t), t) for t in SAMPLES], color="series1", width=1.1)
    a.curve([(t, f2(t)) for t in SAMPLES], color="series2", width=1.1)
    a.label((f1(0.83), 0.83), "L_1", pos="right", size="scriptsize")
    a.label((0.15, f2(0.15)), "L_2", pos="above", size="scriptsize")
    a.point(MEET, r=1.8)
    a.view(-0.25, 1.25, -0.2, 1.2)
    b.segment((0, 0.5), (0.5, 0.5), color="series1", width=2.0)
    b.segment((0.5, 0.5), (1, 0.5), color="series2", width=2.0)
    b.point((0, 0.5), "A", pos="below", color="series1", r=1.9, size="scriptsize")
    b.point((1, 0.5), "B", pos="below", color="series2", r=1.9, size="scriptsize")
    b.point((0.5, 0.5), "L", pos="above", r=2.0, size="scriptsize")
    b.label((0, 0.5), "0", pos="above", size="scriptsize")
    b.label((1, 0.5), "1", pos="above", size="scriptsize")
    b.view(-0.25, 1.25, -0.2, 1.2)
