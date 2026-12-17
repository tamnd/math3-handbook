"""N6, Chapter 4, fig:mfn-staircase. The range cut into slabs, and the sets where phi_2 takes each value.

The function is f(x) = 1 + sin(3x)/2 + x/4 on [0, 3], with values between about 0.89 and 2.16. The slabs are
[k/4, (k + 1)/4), so phi_2 takes the values k/4 for k = 3, ..., 8. Under the x-axis, one row for each value shows
the set {phi_2 = k/4} = {k/4 <= f < (k + 1)/4} as thick segments. The ends of the segments are the points where f
crosses a line k/4, found by bisection.

The program checks the number of pieces of each set: 1, 3, 3, 2, 2 and 1 for k = 3, ..., 8, so {phi_2 = 5/4} has three
pieces, and that the pieces of all rows together cover [0, 3].
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 1 + math.sin(3 * x) / 2 + x / 4


def level(x):
    return min(8, math.floor(4 * f(x)))


M = 6000
GRID = [3 * i / M for i in range(M + 1)]


def cross(a, b):
    la = level(a)
    for _ in range(50):
        m = (a + b) / 2
        if level(m) == la:
            a = m
        else:
            b = m
    return (a + b) / 2


CUTS = [0.0] + [cross(GRID[i], GRID[i + 1]) for i in range(M) if level(GRID[i]) != level(GRID[i + 1])] + [3.0]
PIECES = {}
for a, b in zip(CUTS, CUTS[1:]):
    PIECES.setdefault(level((a + b) / 2), []).append((a, b))
assert sorted(PIECES) == [3, 4, 5, 6, 7, 8]
assert [len(PIECES[k]) for k in range(3, 9)] == [1, 3, 3, 2, 2, 1], PIECES
assert abs(sum(b - a for v in PIECES.values() for a, b in v) - 3) < 1e-12

ROW = 0.2
COLOURS = ["series1", "series2", "series3", "series4", "series5", "series1"]

ALT = ("A wavy graph over the interval from 0 to 3, with values from about 0.9 to 2.2, and light horizontal lines at "
       "every multiple of 1/4. The slab between 5/4 and 3/2 is shaded. Under the x-axis are six rows, labelled 3/4 "
       "up to 2. Each row shows, as thick segments, the parts of the x-axis where the graph lies in the matching "
       "slab. The row for 5/4 has three segments.")


@figure("n6-mfn-staircase", size=(FULL * 0.95, 3.2), aspect="auto", alt=ALT)
def staircase(p):
    p.region([(0, 1.25), (3, 1.25), (3, 1.5), (0, 1.5)], color="series3", k=0.8)
    for k in range(3, 10):
        p.segment((0, k / 4), (3, k / 4), color="light", width=0.4)
    p.axes(0, 3.1, 0.5, 2.3, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[0.75, 1.25, 1.5, 2],
           yticklabels=["3/4", "5/4", "3/2", "2"], origin=(0, 0.5), zero="", over=0.2)
    p.function(f, 0, 3, n=300, color="ink", width=1.2)
    for r, k in enumerate(range(3, 9)):
        y = 0.3 - ROW * r
        p.label((0, y), rf"\varphi_2 = {k}/4", pos="left", size="footnotesize")
        for a, b in PIECES[k]:
            p.segment((a, y), (b, y), color=COLOURS[r], width=2.2)
            p.segment((a, y), (a, f(a)), color="light", width=0.3, dash="dashed")
