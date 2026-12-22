"""D5, Chapter 1, fig:chan-repetition. The failure probability of the repetition codes of length 1, 3, 5 and 7.

For n = 2m + 1 the majority vote fails when at least m + 1 copies flip, so P_n(p) = sum_{i > m} C(n, i) p^i
(1 - p)^(n - i), the formula of prop:chan-repetition. The figure has no logarithmic axis, so the program plots
log10 P_n against p on 0 <= p <= 1/2 and writes the ticks as powers of 10. Each curve starts where P_n = 10^-6.
The program checks the values at p = 0.1 of the caption, the bound p (4p(1 - p))^m at p = 0.1, and that every curve
passes through 1/2 at p = 1/2.
"""

from math import comb, log10

from mhb.figlib import FULL, figure

NS = (1, 3, 5, 7)
YMIN = -6


def fail(n, p):
    m = n // 2
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(m + 1, n + 1))


AT = {n: fail(n, 0.1) for n in NS}
assert [round(AT[n], 4) for n in NS] == [0.1, 0.028, 0.0086, 0.0027], AT
assert all(AT[n] <= 0.1 * (4 * 0.1 * 0.9) ** (n // 2) + 1e-15 for n in NS)
assert all(abs(fail(n, 0.5) - 0.5) < 1e-12 for n in NS)

PS = [k / 2000 for k in range(1, 1001)]
CURVES = {n: [(p, log10(fail(n, p))) for p in PS if fail(n, p) >= 10**YMIN] for n in NS}

ALT = ("A plot of the failure probability against p from 0 to 0.5, on a logarithmic vertical scale from 10^-6 to 1. "
       "Four rising curves, for n = 1, 3, 5 and 7, meet at the value 1/2 at p = 1/2. For small p the longer codes "
       "fail far less often: at p = 0.1, marked by dots, the values are 0.1, 0.028, 0.0086 and 0.0027.")


@figure("d5-chan-repetition", size=(FULL, 2.5), aspect="auto", alt=ALT)
def repetition(c):
    c.axes(0, 0.5, YMIN, 0, xlabel="p", ylabel=r"P_n", origin=(0, YMIN), xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], yticks=list(range(YMIN, 1)),
           yticklabels=[f"10^{{{k}}}" if k else "1" for k in range(YMIN, 1)], grid=True, over=0.03, zero="")
    for k, n in enumerate(NS):
        col = f"series{k + 1}"
        c.curve(CURVES[n], color=col)
        c.point((0.1, log10(AT[n])), color=col)
        y = -3.2 - 0.7 * k
        c.segment((0.36, y), (0.40, y), color=col)
        c.label((0.41, y), f"n = {n}", pos="right", size="scriptsize", color=col)
