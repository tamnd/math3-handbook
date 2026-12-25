"""N9, Chapter 5, fig:pht-tychonoff. Partial sums of Tychonoff's series at t = 0.3.

For t > 0 the derivative of exp(-1/t^2) of the order k is p_k(1/t) exp(-1/t^2) with p_0 = 1 and
p_(k+1)(s) = 2 s^3 p_k(s) - s^2 p_k'(s). The program works with 60 decimal digits and terms up to k = 160. It checks the
table of ex:pht-tychonoff. The vertical scale is v for |v| <= 1 and sign(v)(1 + log10 |v|) beyond.
"""

import math
from decimal import Decimal, getcontext

from mhb.figlib import FULL, figure

getcontext().prec = 60
ORDER, XMAX = 160, 6.0


def derivatives(t):
    s, polys = 1 / Decimal(t), [{0: 1}]
    for _ in range(ORDER):
        q = {}
        for e, a in polys[-1].items():
            q[e + 3] = q.get(e + 3, 0) + 2 * a
            if e:
                q[e + 1] = q.get(e + 1, 0) - e * a
        polys.append(q)
    flat = (-s * s).exp()
    return [sum(a * s ** e for e, a in p.items()) * flat for p in polys]


COEFFS = [d / math.factorial(2 * k) for k, d in enumerate(derivatives("0.3"))]


def partial(x, m):
    y, total = Decimal(repr(x)) ** 2, Decimal(0)
    for a in reversed(COEFFS[:m + 1]):
        total = total * y + a
    return float(total)


TABLE = {5: (87.1, 1.31e3, 1.12e4), 10: (290, 6.95e4, 4.05e6), 20: (10.3, 4.76e5, 7.09e8), 40: (3.60, -71.2, -7.68e9),
         ORDER: (3.60, 0.204, 0.729)}
for m, row in TABLE.items():
    for x, v in zip((3.0, 4.0, 5.0), row):
        assert abs(partial(x, m) / v - 1) < 0.006
assert abs(float(COEFFS[ORDER]) * XMAX ** (2 * ORDER)) < 1e-20


def scale(v):
    return v if abs(v) <= 1 else math.copysign(1 + math.log10(abs(v)), v)


ALT = ("Curves over x from 0 to 6 on a scale that is linear between -1 and 1 and logarithmic beyond. The thick curve stays "
       "between -3 and 6. Four thin curves follow it at first and then leave it at once, the one with the fewest terms "
       "first. The curve with the terms up to 40 leaves it near x = 3.8 and falls below minus ten to the tenth.")


@figure("n9-pht-tychonoff", size=(FULL * 0.85 * 0.95, 2.9), aspect="auto", alt=ALT)
def tychonoff(c):
    hi, lo, n = 11, -11, 900
    xs = [XMAX * j / n for j in range(n + 1)]
    full = [scale(partial(x, ORDER)) for x in xs]
    c.axes(0, XMAX, lo, hi, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[-10, -7, -4, -1, 1, 4, 7, 10],
           yticklabels=["-10^9", "-10^6", "-10^3", "-1", "1", "10^3", "10^6", "10^9"], over=0.45, zero="0", bare=("x4",))
    c.label((4, 0), "4", pos="below right", size="footnotesize", gap=2.6)
    c.path(list(zip(xs, full)), color="ink", width=1.4)
    for m, col in ((5, "series2"), (10, "series1"), (20, "series3"), (40, "muted")):
        pts = [(x, scale(partial(x, m))) for x in xs]
        k = next((j for j, p in enumerate(pts) if not lo <= p[1] <= hi), len(pts))
        c.path(pts[:k], color=col, width=0.6)
        c.label(pts[k - 1], f"k = {m}", pos="left" if m == 40 else "right", size="scriptsize", color=col, gap=3)
