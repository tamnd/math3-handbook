"""T2, Chapter 1, fig:nfld-real-dense. The numbers a + b sqrt 2 under both embeddings and under one.

The point of a + b sqrt 2 is (s, t) = (a + b sqrt 2, a - b sqrt 2). The program finds all points with |s|, |t| <= 4 and
checks their number against the formulas a = (s + t)/2 and b = (s - t)/(2 sqrt 2), which bound a and b. The marks on
the line below are the values s. The program checks that they are all different and that more points fill the line.
"""

import math

from mhb.figlib import WIDE, figure

R2 = math.sqrt(2)
M = 4.0


def points(m, n=60):
    return [(a, b) for a in range(-n, n + 1) for b in range(-n, n + 1)
            if abs(a + b * R2) <= M and abs(a - b * R2) <= m]


PTS = points(M)
assert all(abs(a) <= M and abs(b) <= M / R2 for a, b in PTS)
S = sorted(a + b * R2 for a, b in PTS)
assert min(y - x for x, y in zip(S, S[1:])) > 0.05


def gap(m):
    s = sorted(a + b * R2 for a, b in points(m))
    return max(y - x for x, y in zip(s, s[1:]))


assert gap(40) < 0.2 < gap(M)   # a larger range of t fills the line

ALT = ("A slanted lattice of dots in the square from -4 to 4, drawn with the axes s = a + b sqrt 2 and "
       "t = a - b sqrt 2. The points of 1 and of sqrt 2 are marked and span a cell. Below the square, a line carries a "
       "mark under each dot, at irregular distances.")


@figure("t2-nfld-real-dense", size=(WIDE, 3.5), alt=ALT)
def plot(c):
    c.region([(0, 0), (1, 1), (1 + R2, 1 - R2), (R2, -R2)], color="accent")
    c.axes(-4, 4, -4, 4, xlabel="s", ylabel="t", xticks=(), yticks=(), over=0.4, zero="")
    for a, b in PTS:
        c.point((a + b * R2, a - b * R2), color="accent", r=1.8)
    c.label((1, 1), "1", pos="above", size="footnotesize")
    c.label((R2, -R2), r"\sqrt 2", pos="below", size="footnotesize")
    c.segment((-4.4, -5.2), (4.4, -5.2), color="muted", width=0.5)
    for s in S:
        c.segment((s, -5.0), (s, -5.4), color="accent", width=0.8)
    c.label((4.4, -5.2), "s", pos="right", size="footnotesize")
