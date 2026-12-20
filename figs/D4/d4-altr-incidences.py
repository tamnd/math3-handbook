"""D4, Chapter 2, fig:altr-incidences. A grid of points and lines with many incidences, for k = 3.

The points are {1, 2, 3} x {1, ..., 18}, and the lines are y = a x + b with a in {1, 2, 3} and b in {1, ..., 9}. The
method: the program counts the points of the grid on each line, checks that each line holds 3 of them, so that there
are 81 incidences, and finds the lines through the point (2, 9). They are the lines with b = 9 - 2a.
"""

from mhb.figlib import FULL, figure, style

K = 3
PTS = [(x, y) for x in range(1, K + 1) for y in range(1, 2 * K * K + 1)]
LINES = [(a, b) for a in range(1, K + 1) for b in range(1, K * K + 1)]
INC = {(a, b): [p for p in PTS if p[1] == a * p[0] + b] for a, b in LINES}
assert len(PTS) == 54 and len(LINES) == 27
assert all(len(v) == K for v in INC.values()) and sum(len(v) for v in INC.values()) == 81
HERE = (2, 9)
THROUGH = [ab for ab in LINES if HERE in INC[ab]]
assert THROUGH == [(1, 7), (2, 5), (3, 3)]

ALT = ("Three columns of 18 dots at x = 1, 2 and 3, and 27 gray segments, each through one dot of each column. Three "
       "of the segments are colored; they all pass through the dot at x = 2, y = 9.")


@figure("d4-altr-incidences", size=(FULL * 0.8, 3.2), aspect="auto", alt=ALT)
def incidences(c):
    c.axes(0.5, 3.5, 0, 19, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[3, 6, 9, 12, 15, 18],
           origin=(0.5, 0))
    for a, b in LINES:
        if (a, b) not in THROUGH:
            c.segment((1, a + b), (K, a * K + b), color="light", width=style.CTRL)
    for a, b in THROUGH:
        c.segment((1, a + b), (K, a * K + b), color="accent", width=style.CURVE)
    for p in PTS:
        c.point(p, r=1.5)
    c.point(HERE, color="accent", r=2.4)
