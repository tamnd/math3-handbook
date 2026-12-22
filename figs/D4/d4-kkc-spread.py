"""D4, Chapter 12, fig:kkc-spread. The uniform measure on the perfect matchings of K_n is spread: for a set T of t
edges, the t-th root of the fraction of the matchings that contain T is at most tau = ((n-1)!!)^(-2/n).

The method: for a matching T with t edges the fraction is 1/((n-1)(n-3)...(n-2t+1)), and a set of edges that is not
a matching lies in no perfect matching. For n = 6, 8 and 10 the program lists all perfect matchings and all their
subsets, and checks that the largest fraction for each size t equals the formula. It plots the t-th root of the
formula for n = 6, 8, 10 and 12 and t = 1, ..., n/2, with a dashed line at tau for each n, and checks that each
root is at most tau, with equality at t = n/2. It checks the values of the caption.
"""

import itertools
from collections import Counter
from fractions import Fraction

from mhb.figlib import WIDE, figure

NS = (6, 8, 10, 12)
COLORS = {6: "series1", 8: "series2", 10: "series3", 12: "series4"}


def matchings(vs):
    if not vs:
        yield ()
        return
    a = vs[0]
    for i in range(1, len(vs)):
        rest = vs[1:i] + vs[i + 1:]
        for m in matchings(rest):
            yield ((a, vs[i]),) + m


def dfact(m):
    r = 1
    while m > 1:
        r, m = r * m, m - 2
    return r


def frac(n, t):
    d = 1
    for i in range(t):
        d *= n - 1 - 2 * i
    return Fraction(1, d)


for n in (6, 8, 10):
    pms = list(matchings(tuple(range(n))))
    assert len(pms) == dfact(n - 1)
    cnt = Counter()
    for m in pms:
        for t in range(1, n // 2 + 1):
            for sub in itertools.combinations(m, t):
                cnt[sub] += 1
    for t in range(1, n // 2 + 1):
        top = max(c for s, c in cnt.items() if len(s) == t)
        assert Fraction(top, len(pms)) == frac(n, t)


def tau(n):
    return dfact(n - 1) ** (-2 / n)


def root(n, t):
    return float(frac(n, t)) ** (1 / t)


for n in NS:
    for t in range(1, n // 2 + 1):
        assert root(n, t) <= tau(n) + 1e-12
    assert abs(root(n, n // 2) - tau(n)) < 1e-12
assert f"{tau(6):.4f}" == "0.4055" and f"{root(6, 1):.4f}" == "0.2000" and f"{root(6, 2):.4f}" == "0.2582"
assert f"{tau(12):.4f}" == "0.2141"

ALT = ("A plot against t from 1 to 6, for n = 6, 8, 10 and 12. For each n a polyline of dots rises from 1/(n-1) at "
       "t = 1 and meets a dashed horizontal line at tau at t = n/2. The lines are at about 0.41, 0.31, 0.25 and "
       "0.21.")


@figure("d4-kkc-spread", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def spread(c):
    c.axes(0, 6.9, 0, 0.45, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.1, 0.2, 0.3, 0.4], over=0.04)
    for n in NS:
        col = COLORS[n]
        pts = [(t, root(n, t)) for t in range(1, n // 2 + 1)]
        c.segment((0.6, tau(n)), (6.2, tau(n)), color=col, dash="dashed", width=0.6)
        c.curve(pts, color=col)
        for p in pts:
            c.point(p, r=1.6, color=col)
        c.label((6.2, tau(n)), rf"n = {n}", pos="right", size="footnotesize", color=col)
