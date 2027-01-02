"""C21, Chapter 4, fig:lmkh-long-path. The lengths of the Lemke-Howson paths in the games of Savani and von Stengel.

Source: R. Savani and B. von Stengel, Hard-to-solve bimatrix games, Econometrica 74 (2006), Section 3. For the
d x d game of their construction (d even) the longest path, with the dropped label 1, has f_{3d/2} - 1 steps, where
f_0 = 1, f_1 = 2 and f_{t+1} = f_t + f_{t-1}; the path with the dropped label 3d/2 is about the shortest, and its
lengths for d = 2, 4, ..., 12 are 4, 10, 16, 42, 68, 178, twice the Fibonacci numbers 2, 5, 8, 21, 34, 89 with every
third one left out. The program computes the first row from the recursion, checks both rows against the numbers
quoted in the text, and draws them on a logarithmic scale.
"""

import math

from mhb.figlib import WIDE, figure

D = [2, 4, 6, 8, 10, 12]


def f(t):
    a, b = 1, 2
    for _ in range(t):
        a, b = b, a + b
    return a


LONG = [f(3 * d // 2) - 1 for d in D]
assert LONG == [4, 20, 88, 376, 1596, 6764]
SHORT = [4, 10, 16, 42, 68, 178]
FIB = [1, 2]
while len(FIB) < 12:
    FIB.append(FIB[-1] + FIB[-2])
assert [x // 2 for x in SHORT] == [FIB[t] for t in (1, 3, 4, 6, 7, 9)]   # 2, 5, 8, 21, 34, 89
assert all(s <= l for s, l in zip(SHORT, LONG))

ALT = ("A plot with the size d = 2, 4, ..., 12 across and the number of steps up on a logarithmic scale from 1 to "
       "10^4. The upper points, N(d, 1), are 4, 20, 88, 376, 1596 and 6764 and lie close to a straight line. The "
       "lower points, N(d, 3d/2), are 4, 10, 16, 42, 68 and 178, and they also rise along a straight line, more "
       "slowly.")


@figure("c21-lmkh-long-path", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def long_path(p):
    p.axes(0, 13, 0, 4.2, xlabel="d", ylabel="N", xticks=D, yticks=[0, 1, 2, 3, 4],
           yticklabels=["1", "10", "10^2", "10^3", "10^4"], grid=True)
    up = [(d, math.log10(v)) for d, v in zip(D, LONG)]
    lo = [(d, math.log10(v)) for d, v in zip(D, SHORT)]
    p.polyline(up, color="accent", width=1.0)
    p.polyline(lo, color="ink", width=1.0, dash="dashed")
    for pt in up:
        p.point(pt, r=1.6, color="accent")
    for pt in lo:
        p.point(pt, r=1.6)
    p.label(up[-1], "N(d, 1)", pos="above left", color="accent", gap=3.0)
    p.label(lo[-1], "N(d, 3d/2)", pos="below", gap=6.0)
