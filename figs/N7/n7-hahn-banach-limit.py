"""N7, Chapter 4, fig:hahn-banach-limit. The sequence (1, 0, 1, 0, ...) and the averages of its first n terms.

x_k = 1 for odd k and x_k = 0 for even k. The average of the first n terms is A_n x = ceil(n/2)/n, which is 1/2 for
even n and (n + 1)/(2n) for odd n, so A_n x tends to 1/2. The Banach limit built from the averages gives the value 1/2,
and so does each Banach limit. The program checks the formula for A_n x and the bound |A_n x - 1/2| <= 1/(2n).
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

K = 20
NMAX = 40


def x(k):
    return 1 if k % 2 == 1 else 0


A = []
s = 0
for n in range(1, NMAX + 1):
    s += x(n)
    A.append(Fraction(s, n))
assert all(A[n - 1] == Fraction((n + 1) // 2, n) for n in range(1, NMAX + 1))
assert all(abs(A[n - 1] - Fraction(1, 2)) <= Fraction(1, 2 * n) for n in range(1, NMAX + 1))

ALT = ("Two panels. Left: dots at height 1 above the odd k and at height 0 above the even k, for k up to 20. Right: "
       "for n from 1 to 40, dots for the average of the first n terms of the sequence. The dots at even n lie on the "
       "dashed line at height 1/2, and the dots at odd n lie above it and come closer to it as n grows.")


@figure("n7-hahn-banach-limit", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def banach_limit(left, right):
    left.axes(0, K + 1, 0, 1.15, xlabel="k", ylabel="", xticks=[1, 5, 10, 15, 20], yticks=[1], over=1.2)
    for k in range(1, K + 1):
        if x(k):
            left.segment((k, 0), (k, 1), color="series1", width=0.6)
        left.point((k, x(k)), r=1.3 if x(k) else 0.9, color="series1")
    left.caption = "$x = (1, 0, 1, 0, \\ldots)$"
    right.axes(0, NMAX + 1, 0, 1.15, xlabel="n", ylabel="", xticks=[1, 10, 20, 30, 40], yticks=[0.5, 1], over=1.2)
    right.segment((0, 0.5), (NMAX + 1, 0.5), color="series2", width=0.7, dash="dashed")
    for n in range(1, NMAX + 1):
        right.point((n, float(A[n - 1])), r=1.1, color="series1")
    right.caption = "the average $A_n x$ of the first $n$ terms"
