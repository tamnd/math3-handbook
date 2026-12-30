"""D15, Chapter 6, fig:skch-morris. Left: the exact law of the Morris counter X_8 after 8 items, from the recursion
P(X_{n+1} = x + 1) gets P(X_n = x) 2^-x, computed with exact fractions. Right: the mean n of the report
2^{X_n} - 1 and the band n +- sqrt(n(n-1)/2) of one standard deviation, for n = 1, ..., 30.

The program checks the law of X_8 printed in Section 6.7, P(X_8 >= 6) = 15211/2^25, and the mean n and the
variance n(n-1)/2 of the report from the exact laws for all n <= 30.
"""

import math
from fractions import Fraction as Q

from mhb.figlib import figure, style


def law(n):
    p = {0: Q(1)}
    for _ in range(n):
        q = {}
        for x, v in p.items():
            up = Q(1, 2 ** x)
            q[x] = q.get(x, 0) + v * (1 - up)
            q[x + 1] = q.get(x + 1, 0) + v * up
        p = {x: v for x, v in q.items() if v}
    return p


P8 = law(8)
assert P8[1] == Q(1, 128) and P8[2] == Q(2059, 8192) and P8[3] == Q(137277, 262144)
assert P8[4] == Q(832211, 4194304) and P8[5] == Q(614269, 33554432)
assert sum(v for x, v in P8.items() if x >= 6) == Q(15211, 2 ** 25) < Q(46, 100000)
assert sum(P8.values()) == 1 and 0 not in P8
for n in range(31):
    p = law(n)
    m1 = sum(v * 2 ** x for x, v in p.items())
    m2 = sum(v * 4 ** x for x, v in p.items())
    assert m1 == n + 1 and m2 - m1 * m1 == Q(n * (n - 1), 2)
NS = list(range(1, 31))
SD = [math.sqrt(n * (n - 1) / 2) for n in NS]

# Left panel: x in [0, 9] -> [0, 4.5], probability in [0, 0.6] -> [0, 3]. Right panel: n in [0, 30] -> [6.5,
# 12.5], value in [0, 60] -> [0, 3].


def L(x, p):
    return (0.5 * x, 5 * p)


def R(n, v):
    return (6.5 + 0.2 * n, v / 20)


ALT = ("Two plots side by side. Left: a bar chart of the probability of X_8 = x for x from 0 to 8, with a vertical "
       "axis from 0 to 0.6. The bar at 1 is very low, the bar at 2 is about 0.25, the bar at 3 is the tallest, a little "
       "above 0.5, the bar at 4 is about 0.2, the bar at 5 is small, and nothing is visible at 0, 6, 7 and 8. "
       "Right: against n from 1 to 30, a straight line rises from 1 to 30, inside a shaded band that widens "
       "to about 9 to 51 at n = 30.")


@figure("d15-skch-morris", size=(4.5, 2.1), aspect="auto", alt=ALT)
def draw(c):
    # left axes
    c.arrow(L(0, 0), L(9.2, 0), color="ink", width=style.AXIS)
    c.arrow(L(0, 0), L(0, 0.7), color="ink", width=style.AXIS)
    for x in range(9):
        c.tick(L(x + 0.5, 0), (0, 1))
        c.label(L(x + 0.5, 0), str(x), pos="below", size="footnotesize", gap=2.6)
    for p in (0.2, 0.4, 0.6):
        c.tick(L(0, p), (1, 0))
        c.label(L(0, p), f"{p:.1f}", pos="left", size="footnotesize", gap=2.6)
    c.label(L(9.2, 0), "x", pos="above left", size="footnotesize", gap=2)
    for x, v in P8.items():
        bar = [L(x + 0.15, 0), L(x + 0.85, 0), L(x + 0.85, float(v)), L(x + 0.15, float(v))]
        c.region(bar, color="series1", k=0.55)
        c.polygon(bar, color="ink", width=style.CTRL)
    # right axes
    c.arrow(R(0, 0), R(31.5, 0), color="ink", width=style.AXIS)
    c.arrow(R(0, 0), R(0, 68), color="ink", width=style.AXIS)
    for n in (10, 20, 30):
        c.tick(R(n, 0), (0, 1))
        c.label(R(n, 0), str(n), pos="below", size="footnotesize", gap=2.6)
    for v in (20, 40, 60):
        c.tick(R(0, v), (1, 0))
        c.label(R(0, v), str(v), pos="left", size="footnotesize", gap=2.6)
    c.label(R(31.5, 0), "n", pos="above left", size="footnotesize", gap=2)
    band = [R(n, n + s) for n, s in zip(NS, SD)] + [R(n, max(n - s, 0)) for n, s in reversed(list(zip(NS, SD)))]
    c.region(band, color="series2", k=0.8)
    c.curve([R(n, n) for n in NS], color="series1", width=style.CURVE)
