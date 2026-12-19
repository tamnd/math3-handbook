"""N3, Chapter 13, fig:leb-opening.

The first ten rationals of [0, 1] in the order 0, 1, 1/2, 1/3, 2/3, 1/4, 3/4, 1/5, 2/5, 3/5, the k-th one with the open
interval of length eps/2^k around it, for eps = 1/2. Row k of the picture holds the interval around q_k, so that the
intervals do not hide each other; the dots on the axis are the points q_k.

The method: the program lists the fractions by denominator, skipping repeats, and checks that the lengths 2^(-k-1)
add up to less than eps and that each interval contains its point in the middle.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

EPS = 0.5
K = 10
Q = []
for q in range(1, 6):
    for p in range(0, q + 1):
        r = Fraction(p, q)
        if r not in Q:
            Q.append(r)
Q = Q[:K]
assert Q[:5] == [0, 1, Fraction(1, 2), Fraction(1, 3), Fraction(2, 3)] and len(Q) == K
LEN = [EPS / 2 ** k for k in range(1, K + 1)]
assert abs(sum(LEN) - EPS * (1 - 2 ** -K)) < 1e-12 and sum(LEN) < EPS
ALT = ("A number line from 0 to 1 with ten dots at the first rationals. Above it, ten rows: row k holds a short "
       "horizontal bar centred at the k-th rational, and the bars halve in length from row to row, from 1/4 in "
       "row 1 to about 1/2000 in row 10.")


@figure("n3-leb-opening", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def opening(a):
    # No tick at k = 1: the k = 1 interval would cover its label.
    a.axes(-0.2, 1.15, 0, 11, xlabel="", ylabel="k", xticks=[0, 0.5, 1], yticks=[5, 10],
           xticklabels=["0", r"\tfrac12", "1"])
    for k, (q, ln) in enumerate(zip(Q, LEN), start=1):
        x = float(q)
        a.segment((x - ln / 2, k), (x + ln / 2, k), color="series1", width=2.2)
        a.point((x, k), r=1.0, color="series1")
        a.point((x, 0), r=1.2, color="series2")
