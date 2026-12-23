"""N16, Chapter 9, fig:orn-open. The numbers u_n = C(n, floor(n/2)) / 2^n against n, on logarithmic scales.

The program computes u_n for n <= 40 by counting the walks that stay at or above 0, and asserts that the formula agrees.
It asserts that u_n divided by the root of 2/(pi n) differs from 1 by less than 3/(4n) for the drawn n >= 10, and the printed values.
"""

import math

from mhb.figlib import FULL, figure


def u(n):
    return math.exp(math.lgamma(n + 1) - math.lgamma(n // 2 + 1) - math.lgamma(n - n // 2 + 1) - n * math.log(2))


walks = {0: 1}
for n in range(1, 41):
    new = {}
    for h, w in walks.items():
        for g in (h - 1, h + 1):
            if g >= 0:
                new[g] = new.get(g, 0) + w
    walks = new
    assert sum(walks.values()) == math.comb(n, n // 2)
    assert abs(u(n) - math.comb(n, n // 2) / 2 ** n) < 1e-12
NS = sorted({round(10 ** (k / 6)) for k in range(25)})
for n in NS:
    if n >= 10:
        assert abs(u(n) / math.sqrt(2 / (math.pi * n)) - 1) < 3 / (4 * n), n
for n, v, tol in ((10, 0.246, 5e-4), (100, 0.0796, 5e-5), (1000, 0.0252, 5e-5)):
    assert abs(u(n) - v) < tol

ALT = ("Points from n = 1 to n = 10000 on logarithmic scales. They follow a falling straight line of slope minus one half. "
       "The points at 10, 100 and 1000 have the heights 0.246, 0.0796 and 0.0252.")


@figure("n16-orn-open", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def open_brackets(c):
    c.axes(0, 4.25, -2.3, 0.1, xlabel="n", ylabel="u_n", xticks=[0, 1, 2, 3, 4],
           xticklabels=["1", "10", "10^2", "10^3", "10^4"], yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"],
           origin=(0, -2.3), zero="", over=0.0)
    line = [(x, 0.5 * math.log10(2 / math.pi) - x / 2) for x in (0, 4.1)]
    c.segment(*line, color="muted", width=0.8, dash="dashed")
    c.points([(math.log10(n), math.log10(u(n))) for n in NS], color="accent", r=1.7)
    for n, s in ((10, "0.246"), (100, "0.0796"), (1000, "0.0252")):
        c.label((math.log10(n), math.log10(u(n))), s, pos="above right", size="footnotesize", gap=3)
