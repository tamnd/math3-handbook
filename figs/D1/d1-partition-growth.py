"""D1, Chapter 7, fig:gf-partition-growth. The partition numbers p(n) for n <= 200 on a logarithmic scale.

The dots are log_10 p(n). The curve is log_10 of the Hardy and Ramanujan estimate exp(pi sqrt(2n/3)) / (4 n sqrt 3).
The method: the program computes p(n) exactly by the pentagonal recurrence, checks p(100) = 190569292 and
p(200) = 3972999029388, checks it against the product of the series 1/(1 - x^k) for n <= 60, and checks that the
ratio of p(n) to the estimate lies between 0.9 and 1 for 100 <= n <= 200.
"""

import math

from mhb.figlib import WIDE, figure, style

N = 200
p = [1] + [0] * N
for m in range(1, N + 1):
    s, j = 0, 1
    while j * (3 * j - 1) // 2 <= m:
        sign = 1 if j % 2 else -1
        for g in (j * (3 * j - 1) // 2, j * (3 * j + 1) // 2):
            if g <= m:
                s += sign * p[m - g]
        j += 1
    p[m] = s
assert p[100] == 190569292 and p[200] == 3972999029388

q = [1] + [0] * 60
for k in range(1, 61):
    for m in range(k, 61):
        q[m] += q[m - k]
assert q == p[:61]


def hr(n):
    return math.exp(math.pi * math.sqrt(2 * n / 3)) / (4 * n * math.sqrt(3))


assert all(0.9 < p[n] / hr(n) < 1 for n in range(100, N + 1))

ALT = ("A plot with n from 0 to 200 across and the powers of ten from 1 to 10 to the 12 up. Dots for log p(n) rise "
       "fast at first and then more slowly, like a square root. A smooth curve for the Hardy and Ramanujan estimate "
       "runs a little above the dots and meets them for large n.")


@figure("d1-partition-growth", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def growth(c):
    c.axes(0, 205, 0, 13, xlabel="n", ylabel="", xticks=[50, 100, 150, 200], yticks=[0, 3, 6, 9, 12],
           yticklabels=["1", "10^{3}", "10^{6}", "10^{9}", "10^{12}"], zero="")
    c.curve([(n, math.log10(hr(n))) for n in range(2, N + 1)], color="series2", width=style.CURVE)
    for n in range(1, N + 1, 4):
        c.point((n, math.log10(p[n])), color="series1", r=1.2)
    c.label((150, math.log10(hr(150)) + 0.6), r"\frac{e^{\pi\sqrt{2n/3}}}{4n\sqrt{3}}", pos="above left",
            color="series2", size="footnotesize")
    c.label((200, math.log10(p[200])), r"p(n)", pos="below right", color="series1", size="footnotesize")
