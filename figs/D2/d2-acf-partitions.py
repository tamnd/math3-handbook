"""D2, Chapter 11, fig:acf-partitions. log p(n) against two bounds and the formula of Hardy and Ramanujan.

The method: the program computes p(n) for n up to 1000 by Euler's pentagonal recurrence, checks p(100) =
190569292 and p(200) = 3972999029388, and plots log p(n) at every 25th n. The curves are the upper bound
pi sqrt(2n/3), the logarithm of exp(pi sqrt(2n/3))/(4 sqrt 3 n), coloured, and the lower bound 2 sqrt n - 2 log n - 6,
dashed, from the n where it is positive. It checks both bounds for all n up to 1000, and that the formula is within
0.15 of log p(n) for n >= 10.
"""

import math

from mhb.figlib import WIDE, figure, style

N = 1000
P = [1] + [0] * N
for m in range(1, N + 1):
    k, s = 1, 0
    while True:
        g1 = k * (3 * k - 1) // 2
        if g1 > m:
            break
        sign = 1 if k % 2 else -1
        s += sign * P[m - g1]
        g2 = k * (3 * k + 1) // 2
        if g2 <= m:
            s += sign * P[m - g2]
        k += 1
    P[m] = s
assert P[100] == 190569292 and P[200] == 3972999029388


def up(n):
    return math.pi * math.sqrt(2 * n / 3)


def hr(n):
    return up(n) - math.log(4 * math.sqrt(3) * n)


def low(n):
    return 2 * math.sqrt(n) - 2 * math.log(n) - 6


LP = [None] + [math.log(P[n]) for n in range(1, N + 1)]
assert all(low(n) <= LP[n] <= up(n) for n in range(1, N + 1))
assert all(abs(hr(n) - LP[n]) < 0.15 for n in range(10, N + 1))
START = next(n for n in range(1, N) if low(n) > 0)

ALT = ("A chart with n from 0 to 1000 across and the natural logarithm up the side, from 0 to 85. The points log p(n) "
       "rise like a square root curve to about 72 at n = 1000. A black curve above them, the upper bound, ends at 81. "
       "A coloured curve, the formula of Hardy and Ramanujan, runs through the points. A dashed curve below, the "
       "lower bound, starts at n = 47 and ends at 43.")


@figure("d2-acf-partitions", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def partitions(c):
    c.axes(0, N + 30, 0, 85, xlabel="n", ylabel=r"\log p(n)", xticks=[0, 250, 500, 750, 1000],
           yticks=[0, 20, 40, 60, 80])
    xs = list(range(1, N + 1))
    c.polyline([(n, up(n)) for n in xs], color="ink", width=style.VECTOR)
    c.polyline([(n, hr(n)) for n in range(3, N + 1)], color="series1", width=style.CURVE)
    c.polyline([(n, low(n)) for n in range(START, N + 1)], color="ink", width=style.VECTOR, dash="dashed")
    for n in range(25, N + 1, 25):
        c.point((n, LP[n]), color="ink", r=1.3)
    c.label((N, up(N)), r"\pi\sqrt{2n/3}", pos="above left", size="footnotesize")
    c.label((640, low(640)), r"2\sqrt n - 2\log n - 6", pos="below right", size="footnotesize")
