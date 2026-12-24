"""T8, Chapter 2, fig:dcfr-exponents. The exponents mu_n = -log|x - p_n/q_n| / log q_n of the convergents of e and pi.

The program computes e and pi with 80 digits from series, the partial quotients from exact fractions, and checks the values
2.838, 2.459, 2.319 for e and 3.429 and 3.202 for 22/7 and 355/113.
"""

from math import log, log10

from mhb.figlib import FULL, figure

ONE = 10 ** 80


def number_e():
    s, t, k = 0, ONE, 0
    while t:
        s, k = s + t, k + 1
        t //= k
    return s


def arctan_inverse(m):
    s, t, k = 0, ONE // m, 0
    while t:
        s += (-1) ** k * (t // (2 * k + 1))
        t //= m * m
        k += 1
    return s


E, PI = number_e(), 4 * (4 * arctan_inverse(5) - arctan_inverse(239))


def exponents(x, limit):
    """The pairs (q_n, p_n, mu_n) with 2 <= q_n <= limit."""
    u, v, p0, q0, p, q = x, ONE, 0, 1, 1, 0
    out = []
    while True:
        a = u // v
        u, v = v, u - a * v
        p0, q0, p, q = p, q, a * p + p0, a * q + q0
        if q > limit:
            return out
        if q >= 2:
            out.append((q, p, -log(abs(x * q - p * ONE) / (q * ONE)) / log(q)))


LIMIT = 10 ** 12
DE, DP = exponents(E, LIMIT), exponents(PI, LIMIT)
GOOD = {q: round(m, 3) for q, p, m in DE}
assert (GOOD[7], GOOD[71], GOOD[1001]) == (2.838, 2.459, 2.319)
HIGH = {q: (p, round(m, 3)) for q, p, m in DP}
assert HIGH[113] == (355, 3.202) and HIGH[7] == (22, 3.429)
assert all(m < 2.2 for q, p, m in DP if q not in (7, 113))
assert all(m > 2 for q, p, m in DE + DP) and max(m for q, p, m in DE + DP) < 3.5

ALT = ("Two panels with the exponents of convergents over the logarithm of the denominator from 0 to 12. For e the points "
       "come down toward the dashed line at 2, with every third point higher than its neighbors. For pi most points are near 2, and "
       "two points are high: 22/7 at 3.43 and 355/113 at 3.20.")


@figure("t8-dcfr-exponents", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def plot(a, b):
    for c, data, marks in ((a, DE, {7: (r"\tfrac{19}{7}", "above right"), 71: (r"\tfrac{193}{71}", "above right"),
                                    1001: (r"\tfrac{2721}{1001}", "above right")}),
                           (b, DP, {113: (r"\tfrac{355}{113}", "above right"), 7: (r"\tfrac{22}{7}", "above right")})):
        c.view(-1.3, 13.6, 1.66, 3.75)
        c.axes(0, 12.7, 1.8, 3.7, xlabel=r"\log_{10} q_n", ylabel=r"\mu_n", xticks=[3, 6, 9, 12], yticks=[2, 2.5, 3, 3.5],
               origin=(0, 1.8), over=0)
        c.segment((0, 2), (12, 2), color="muted", width=0.6, dash="dashed")
        c.path([(log10(q), m) for q, p, m in data], color="light", width=0.6)
        for q, p, m in data:
            c.point((log10(q), m), color="series1" if q in marks else "ink", r=1.8 if q in marks else 1.2)
            if q in marks:
                c.label((log10(q), m), marks[q][0], pos=marks[q][1], size="scriptsize")
