"""T1, Chapter 7, fig:cfr-sqrt-periods. The length of the period of sqrt(d) for d <= 200.

The program runs the integer recurrence m' = q a - m, q' = (d - m'^2)/q, a' = floor((a_0 + m')/q') for each d that
is not a square, and checks that the period ends with 2 a_0, that the rest is a palindrome, and that the longest
period for d <= 200 is 22, at d = 166.
"""

import math

from mhb.figlib import FULL, figure

DMAX = 200


def period(d):
    a0 = math.isqrt(d)
    m, q, a, out = 0, 1, a0, []
    while a != 2 * a0:
        m = q * a - m
        q = (d - m * m) // q
        a = (a0 + m) // q
        out.append(a)
    return out


PER = {d: period(d) for d in range(2, DMAX + 1) if math.isqrt(d) ** 2 != d}
assert all(p[:-1] == p[-2::-1] for p in PER.values())
L = {d: len(p) for d, p in PER.items()}
assert max(L.values()) == 22 and [d for d in L if L[d] == 22] == [166]
assert L[2] == 1 and L[3] == 2 and L[7] == 4 and L[13] == 5 and L[61] == 11

ALT = ("A scatter plot of the period length of sqrt d against d for the non-square d from 2 to 200. The lengths "
       "start at 1 and 2 and spread out as d grows; the highest point is 22 at d = 166. Orange dots mark the odd "
       "lengths, blue dots the even ones.")


@figure("t1-cfr-sqrt-periods", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, DMAX + 4, 0, 23, xlabel="d", ylabel="", xticks=[50, 100, 150, 200], yticks=[5, 10, 15, 20],
           over=4, grid=False)
    for d, k in L.items():
        c.point((d, k), color="series2" if k % 2 else "series1", r=1.1)
    c.label((166, 22), "d = 166", pos="left", size="scriptsize")
    c.label((61, 11), "d = 61", pos="above", size="scriptsize")
