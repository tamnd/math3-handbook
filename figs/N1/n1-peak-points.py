"""N1, Chapter 3, fig:cpl-peak-points. Peak points give a monotone subsequence.

A term a_m is a peak if no later term is larger. (a) For a_n = (2 + (-1)^n)/n the peaks are the even terms 3/n:
from each one the view to the right (the thin line) meets no point above it, and the peaks form a decreasing
subsequence. (b) For the negative of that sequence there is no peak; each term has a later larger term, and the
greedy choice n_1 = 1, n_2 = 3, n_3 = 5 and so on gives an increasing subsequence (filled points). The method: the
program finds the peaks among the first 40 terms with exact fractions, checks that the peaks are the even indices,
and that the greedy indices in (b) are the odd ones.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

K = 40


def a(n):
    return Fraction(2 + (-1) ** n, n)


def b(n):
    return -a(n)


def peaks(s):
    return [m for m in range(1, K) if all(s(k) <= s(m) for k in range(m + 1, K + 60))]


assert peaks(a) == [m for m in range(1, K) if m % 2 == 0]
assert peaks(b) == []
greedy = [1]
while greedy[-1] < 14:
    greedy.append(next(n for n in range(greedy[-1] + 1, 100) if b(n) > b(greedy[-1])))
assert greedy == [1, 3, 5, 7, 9, 11, 13, 15]
NMAX = 14

ALT = ("Two plots over n = 1 to 14. In the first, points at even n stand higher than their odd neighbours and fall "
       "toward 0; from each even point a thin horizontal line runs to the right without meeting a higher point. In "
       "the second, the picture is turned upside down: points lie below the axis and rise toward 0, and the points "
       "at odd n are filled and form a rising chain.")


@figure("n1-peak-points", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def peak(p, q):
    p.axes(0, NMAX + 0.5, 0, 1.7, xlabel="n", ylabel="", xticks=[2, 6, 10, 14], yticks=[0.5, 1, 1.5])
    for n in range(1, NMAX + 1):
        if n % 2 == 0:
            p.segment((n, float(a(n))), (NMAX + 0.5, float(a(n))), color="accent", width=style.GRID)
            p.point((n, float(a(n))), r=1.6, color="accent")
        else:
            p.point((n, float(a(n))), r=1.4, color="ink", hollow=True)
    p.caption = "peaks: a decreasing subsequence"
    q.axes(0, NMAX + 0.5, -1.7, 0.1, xlabel="n", ylabel="", xticks=[1, 5, 9, 13], yticks=[-1.5, -1, -0.5, 0],
           origin=(0, -1.7), zero="")
    q.segment((0, 0), (NMAX + 0.5, 0), color="muted", width=style.CTRL, dash="dashed")
    for n in range(1, NMAX + 1):
        if n in greedy:
            q.point((n, float(b(n))), r=1.6, color="accent")
        else:
            q.point((n, float(b(n))), r=1.4, color="ink", hollow=True)
    q.path([(n, float(b(n))) for n in greedy if n <= NMAX], color="accent", width=style.GRID)
    q.caption = "no peaks: an increasing subsequence"
