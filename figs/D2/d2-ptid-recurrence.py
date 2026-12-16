"""D2, Chapter 5, fig:ptid-recurrence. The partition numbers p(n) for n <= 60 on a logarithmic scale.

For n = 30 the terms of Euler's recurrence are marked: p(29) and p(28) with the sign +, p(25) and p(23) with -,
p(18) and p(15) with +, p(8) and p(4) with -. The method: the program computes p(n) by the recurrence, checks it
against the product of the series 1/(1 - q^j) for n <= 60, and checks that the eight marked terms give p(30) = 5604.
"""

import math

from mhb.figlib import WIDE, figure, style

N = 60
p = [1] + [0] * N
for m in range(1, N + 1):
    k, s = 1, 0
    while k * (3 * k - 1) // 2 <= m:
        for g in (k * (3 * k - 1) // 2, k * (3 * k + 1) // 2):
            if g <= m:
                s += (1 if k % 2 else -1) * p[m - g]
        k += 1
    p[m] = s
q = [1] + [0] * N
for j in range(1, N + 1):
    for m in range(j, N + 1):
        q[m] += q[m - j]
assert p == q and p[30] == 5604 and p[60] == 966467

T = 30
TERMS = [(1, 1), (2, 1), (5, -1), (7, -1), (12, 1), (15, 1), (22, -1), (26, -1)]
assert sum(s * p[T - g] for g, s in TERMS) == p[T]

ALT = ("A plot with n from 0 to 60 across and a logarithmic scale up to a million. Dots for p(n) rise along a curve "
       "that bends down. At n = 30 the dot is marked, and the eight dots at n = 29, 28, 25, 23, 18, 15, 8 and 4 are "
       "drawn larger in two colours, for the terms added and the terms subtracted.")


@figure("d2-ptid-recurrence", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def recurrence(c):
    c.axes(0, 62, 0, 6.2, xlabel="n", ylabel="", xticks=[10, 20, 30, 40, 50, 60], yticks=[0, 2, 4, 6],
           yticklabels=["1", "10^{2}", "10^{4}", "10^{6}"], zero="")
    for n in range(1, N + 1):
        c.point((n, math.log10(p[n])), color="muted", r=1.0)
    for g, s in TERMS:
        n = T - g
        c.point((n, math.log10(p[n])), color="series1" if s > 0 else "series2", r=2.0, hollow=s < 0)
    c.point((T, math.log10(p[T])), color="ink", r=2.2)
    c.label((T, math.log10(p[T])), r"p(30) = 5604", pos="above left", size="footnotesize")
    c.label((40, 1.6), r"+\ p(29), p(28), p(18), p(15)", pos="right", color="series1", size="footnotesize")
    c.label((40, 0.8), r"-\ p(25), p(23), p(8), p(4)", pos="right", color="series2", size="footnotesize")
