"""D2, Chapter 10, fig:pol-graph-counts. The numbers of graphs and connected graphs up to isomorphism, on a log scale.

The method: the program computes g_n as the sum over the partitions m of n of 2^c(m) / z_m, where c(m) is the number
of cycles on the pairs, sum over k < l of m_k m_l gcd(k, l), plus sum over k of k m_k (m_k - 1) / 2 + m_k floor(k/2).
It checks g_1 to g_10 against A000088, finds c_n by inverting the multiset construction, checks c_1 to c_10, and
checks that g_n n! / 2^binom(n, 2) is below 1.24 at n = 10.
"""

import math
from fractions import Fraction
from math import comb, factorial, gcd

from mhb.figlib import WIDE, figure, style


def partitions(n, top=None):
    top = top or n
    if n == 0:
        yield []
        return
    for k in range(min(n, top), 0, -1):
        for rest in partitions(n - k, k):
            yield [k] + rest


def count(n):
    s = Fraction(0)
    for p in partitions(n):
        m = {k: p.count(k) for k in set(p)}
        ks = sorted(m)
        c = sum(m[a] * m[b] * gcd(a, b) for i, a in enumerate(ks) for b in ks[i + 1:])
        c += sum(k * m[k] * (m[k] - 1) // 2 + m[k] * (k // 2) for k in ks)
        z = 1
        for k in ks:
            z *= k ** m[k] * factorial(m[k])
        s += Fraction(2 ** c, z)
    assert s.denominator == 1
    return int(s)


N = 10
G = [1] + [count(n) for n in range(1, N + 1)]
assert G[1:] == [1, 2, 4, 11, 34, 156, 1044, 12346, 274668, 12005168]


def connected(g):
    # g = MSET(c): log G = sum_k C(x^k)/k, inverted term by term with the Euler transform
    n = len(g) - 1
    b = [0] * (n + 1)
    for i in range(1, n + 1):
        b[i] = i * g[i] - sum(b[k] * g[i - k] for k in range(1, i))
    c = [0] * (n + 1)
    for i in range(1, n + 1):
        s = b[i] - sum(d * c[d] for d in range(1, i) if i % d == 0)
        c[i] = s // i
    return c


C = connected(G)
assert C[1:] == [1, 1, 2, 6, 21, 112, 853, 11117, 261080, 11716571]
LEAD = [0] + [2 ** comb(n, 2) / factorial(n) for n in range(1, N + 1)]
assert 1.23 < G[10] / LEAD[10] < 1.24

ALT = ("A chart with n from 1 to 10 across and log base 10 of the count up the side, from 0 to 8. Two series of "
       "points joined by lines: g_n, the graphs on n vertices up to isomorphism, and c_n, the connected ones. A "
       "dashed curve shows 2 to the power n choose 2 over n factorial. The curve is far below g_n for small n and "
       "comes close to both series by n = 10, where g_n is 12005168 and c_n is 11716571.")


@figure("d2-pol-graph-counts", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def counts(c):
    c.axes(0.5, N + 0.5, -1, 8, xlabel="n", ylabel=r"\log_{10}", xticks=list(range(1, N + 1)),
           yticks=[0, 2, 4, 6, 8])
    pl = [(n / 10, math.log10(LEAD[int(n / 10)] if n % 10 == 0 else 2 ** (n / 10 * (n / 10 - 1) / 2) /
                              math.gamma(n / 10 + 1))) for n in range(10, 10 * N + 1)]
    c.polyline(pl, color="muted", width=style.VECTOR, dash="dashed")
    pg = [(n, math.log10(G[n])) for n in range(1, N + 1)]
    pc = [(n, math.log10(C[n])) for n in range(1, N + 1)]
    c.polyline(pg, color="series1", width=style.VECTOR)
    c.polyline(pc, color="series2", width=style.VECTOR)
    for p in pg:
        c.point(p, color="series1", r=1.8)
    for p in pc:
        c.point(p, color="series2", r=1.8, hollow=True)
    c.point((1.3, 7.3), color="series1", r=1.8)
    c.label((1.3, 7.3), "g_n", pos="right", size="footnotesize", color="series1")
    c.point((1.3, 6.3), color="series2", r=1.8, hollow=True)
    c.label((1.3, 6.3), "c_n", pos="right", size="footnotesize", color="series2")
    c.segment((1.0, 5.2), (1.6, 5.2), color="muted", width=style.VECTOR, dash="dashed")
    c.label((1.6, 5.2), r"2^{\binom{n}{2}}/n!", pos="right", size="footnotesize", color="muted")
