"""D4, Chapter 5, fig:lll-ramsey. Three lower bounds for the Ramsey number R(k, k), divided by k 2^(k/2).

For each k from 4 to 100 the program finds three numbers n with R(k, k) > n, with exact integers.
- First moment (eq:fmm-ramsey-mean of Chapter 1): the largest n with C(n, k) 2^(1 - C(k, 2)) < 1.
- Deletion (thm:altr-ramsey-deletion): the largest value of n - C(n, k) 2^(1 - C(k, 2)), reached at the largest n
  with C(n - 1, k - 1) 2^(1 - C(k, 2)) < 1.
- Local lemma (thm:lll-ramsey): the largest n with e (d + 1) 2^(1 - C(k, 2)) <= 1, where
  d = sum_{i=2}^{k-1} C(k, i) C(n - k, k - i) is the number of other k-sets that share at least 2 vertices with a
  given one. The test of the inequality uses logarithms.
The dashed lines are the limits 1/(e sqrt 2), 1/e and sqrt(2)/e of the three ratios. The program checks the values
for k = 10 and k = 20, that the local lemma beats the first moment for 10 <= k <= 100 and the deletion for
17 <= k <= 100, and that the ratios at k = 100 are 0.267, 0.370 and 0.478 to three places.
"""

import math
from math import comb

from mhb.figlib import FULL, figure, style

KS = range(4, 101)


def largest(ok, n0):
    lo = n0
    assert ok(lo)
    hi = lo + 1
    while ok(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ok(mid):
            lo = mid
        else:
            hi = mid
    return lo


def first(k):
    lim = 2 ** (comb(k, 2) - 1)
    return largest(lambda n: comb(n, k) < lim, k)


def deletion(k):
    lim = 2 ** (comb(k, 2) - 1)
    n = largest(lambda n: comb(n - 1, k - 1) < lim, k)
    return n - comb(n, k) / lim, n


def lll(k):
    def ok(n):
        d = sum(comb(k, i) * comb(n - k, k - i) for i in range(2, k))
        return math.log(d + 1) + (1 - comb(k, 2)) * math.log(2) + 1 <= 0
    return largest(ok, k)


def scale(k):
    return k * 2 ** (k / 2)


F = {k: first(k) for k in KS}
D = {k: deletion(k) for k in KS}
L = {k: lll(k) for k in KS}
assert (F[10], D[10][1], L[10]) == (100, 127, 104) and abs(D[10][0] - 115.11) < 0.005
assert (F[20], D[20][1], L[20]) == (5817, 7838, 7753) and abs(D[20][0] - 7446.46) < 0.005
assert [k for k in KS if L[k] > F[k]] == list(range(10, 101))
assert [k for k in KS if L[k] > D[k][0]] == list(range(17, 101))
R100 = [round(v / scale(100), 3) for v in (F[100], D[100][0], L[100])]
assert R100 == [0.267, 0.370, 0.478], R100
LIMITS = (1 / (math.e * math.sqrt(2)), 1 / math.e, math.sqrt(2) / math.e)

ALT = ("A plot against k from 4 to 100 of three lower bounds for R(k, k), each divided by k 2^(k/2). The first "
       "moment bound falls from about 0.38 to 0.27, the deletion bound stays between 0.36 and 0.37, and the local "
       "lemma bound rises from about 0.31 to 0.48 and passes the deletion bound at k = 17. Three dashed level "
       "lines at 0.26, 0.37 and 0.52 mark the limits.")


@figure("d4-lll-ramsey", size=(FULL, 2.4), aspect="auto", alt=ALT)
def ramsey(c):
    # the y unit is 1/100 of a ratio, so that `over` means about the same length on both axes
    c.axes(0, 100, 20, 55, xlabel="k", ylabel="", xticks=[4, 20, 40, 60, 80, 100],
           yticks=[20, 30, 40, 50], yticklabels=["0.2", "0.3", "0.4", "0.5"], origin=(0, 20), zero="", over=3)
    series = (("series1", {k: F[k] for k in KS}, "first moment"), ("series2", {k: D[k][0] for k in KS}, "deletion"),
              ("series3", L, "local lemma"))
    for (col, vals, name), lim in zip(series, LIMITS):
        c.segment((0, 100 * lim), (100, 100 * lim), color=col, width=style.CTRL, dash="dashed")
        c.curve([(k, 100 * vals[k] / scale(k)) for k in KS], color=col, width=style.VECTOR)
        c.text((101, 100 * vals[100] / scale(100)), name, pos="right", color=col, size="footnotesize")
