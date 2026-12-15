"""T1, Chapter 8, fig:pell-sizes. The number of digits of the least solution x_1 of x^2 - d y^2 = 1 for d <= 200.

The program finds x_1 + y_1 sqrt(d) from the continued fraction of sqrt(d): the convergent p_{k-1}/q_{k-1} at the
end of the first period when the period length k is even, and p_{2k-1}/q_{2k-1} when k is odd. It checks the
solutions and the record holders d = 61 (10 digits), d = 109 (15 digits) and d = 181 (19 digits).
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
    return a0, out


def least(d):
    a0, per = period(d)
    terms = [a0] + per + (per if len(per) % 2 else [])
    p0, q0, p1, q1 = 1, 0, a0, 1
    for a in terms[1:-1]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
    return p1, q1


SOL = {d: least(d) for d in range(2, DMAX + 1) if math.isqrt(d) ** 2 != d}
assert all(x * x - d * y * y == 1 for d, (x, y) in SOL.items())
DIG = {d: len(str(x)) for d, (x, _) in SOL.items()}
assert SOL[61] == (1766319049, 226153980) and SOL[109][0] == 158070671986249
assert SOL[181][0] == 2469645423824185801 and max(DIG.values()) == 19
REC, best = [], 0
for d in sorted(DIG):
    if DIG[d] > best:
        best = DIG[d]
        REC.append(d)
assert REC == [2, 10, 13, 29, 46, 61, 109, 181]

ALT = ("A scatter plot of the number of digits of the least solution x_1 against d for the non-square d from 2 to "
       "200. Most points lie below 8 digits, but a few jump high: d = 61 with 10 digits, d = 109 with 15 digits and "
       "d = 181 with 19 digits, marked in orange.")


@figure("t1-pell-sizes", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, DMAX + 4, 0, 20.5, xlabel="d", ylabel="", xticks=[50, 100, 150, 200], yticks=[5, 10, 15],
           over=3, grid=False)
    for d, n in DIG.items():
        big = d in (61, 109, 181)
        c.point((d, n), color="series2" if big else "series1", r=1.4 if big else 1.0)
    for d in (61, 109, 181):
        c.label((d, DIG[d]), f"d = {d}", pos="left", size="scriptsize")
