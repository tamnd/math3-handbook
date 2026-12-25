"""A8, Chapter 8, fig:symr-partitions. The number p(n) of partitions of n for n = 1, ..., 30, on a logarithmic scale.

The program counts the partitions by the recurrence on the largest part, and checks p(1), ..., p(10) = 1, 2, 3, 5, 7,
11, 15, 22, 30, 42 and p(30) = 5604. It also counts the classes of S_n for n <= 7 by brute force over the cycle types
of all permutations, and checks that they are p(n). The points are drawn at log10 p(n).
"""

import itertools
import math

from mhb.figlib import FULL, figure

M = 30
P = [[0] * (M + 1) for _ in range(M + 1)]
for m in range(M + 1):
    P[0][m] = 1
for n in range(1, M + 1):
    for m in range(1, M + 1):
        P[n][m] = P[n][m - 1] + (P[n - m][m] if m <= n else 0)
p = [P[n][n] for n in range(M + 1)]
assert p[1:11] == [1, 2, 3, 5, 7, 11, 15, 22, 30, 42] and p[30] == 5604


def cycle_type(q):
    seen, out = set(), []
    for i in range(len(q)):
        if i not in seen:
            k, j = 0, i
            while j not in seen:
                seen.add(j)
                j = q[j]
                k += 1
            out.append(k)
    return tuple(sorted(out))


for n in range(1, 8):
    assert len({cycle_type(q) for q in itertools.permutations(range(n))}) == p[n]

ALT = ("A plot of p(n) against n for n from 1 to 30, with a logarithmic vertical axis marked 1, 10, 100, 1000 and "
       "10000. The points rise from p(1) = 1 along a curve that bends slightly downward, to p(30) = 5604. The points "
       "p(10) = 42 and p(30) = 5604 are labeled.")
SX, SY = 0.38, 1.0


@figure("a8-symr-partitions", size=(FULL, 2.6), alt=ALT)
def plot(c):
    c.axes(0, M * SX, 0, 4.0 * SY, xlabel="n", ylabel="p(n)", xticks=[k * 5 * SX for k in range(1, 7)],
           xticklabels=[str(5 * k) for k in range(1, 7)], yticks=[0, SY, 2 * SY, 3 * SY, 4 * SY],
           yticklabels=["1", "10", "100", "1000", "10000"], grid=True, zero="")
    pts = [(n * SX, math.log10(p[n]) * SY) for n in range(1, M + 1)]
    for q in pts:
        c.point(q, color="accent", r=1.6)
    c.label(pts[9], "p(10) = 42", pos="above left", size="footnotesize", halo=True)
    c.label(pts[29], "p(30) = 5604", pos="below right", size="footnotesize", halo=True)
