"""S18, Chapter 5, fig:cmpd-loan (04-cmpd-saving.md).

A loan of 10000 at 8 %, paid back in 5 yearly payments R. The debt is flat during a year, rises by 8 % at its end
and falls by R. One unit of height stands for 1000.
"""
from mhb.figlib import FULL, figure

U = 1000
m, L, n = 1.08, 10000, 5
R = L * 0.08 * m ** n / (m ** n - 1)
B = [L]
for _ in range(n):
    B.append(B[-1] * m - R)
assert round(R, 2) == 2504.56 and [round(b, 2) for b in B[1:]] == [8295.44, 6454.51, 4466.3, 2319.04, 0]


@figure("s18-cmpd-loan", size=(FULL * 0.9, 2.7), aspect="auto", alt="A sawtooth for 5 years. The debt starts at 10000. During each year the interest lifts it by 8 percent, and at the end of the year the payment 2504.56 makes it fall. After the payments it is 8295.44, 6454.51, 4466.30, 2319.04 and 0. The falls in the debt grow each year.")
def loan(c):
    c.axes(0, 5.6, 0, 11.4, xlabel=r"\text{year}", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[2, 4, 6, 8, 10],
           yticklabels=["2000", "4000", "6000", "8000", "10000"])
    c.point((0, L / U), color="ink")
    for k in range(n):
        lo, hi, nxt = B[k] / U, B[k] * m / U, B[k + 1] / U
        c.segment((k, lo), (k + 1, hi), color="series2")
        c.arrow((k + 1, hi), (k + 1, nxt + 0.08), color="series1")
        c.point((k + 1, nxt), color="series1")
        if k < n - 1:
            c.label((k + 1, nxt), f"{B[k + 1]:.2f}", pos="left", size="scriptsize")
    c.label((0.5, (B[0] + B[0] * m) / 2 / U), r"+8\,\%", pos="above left", color="series2", size="footnotesize")
    c.label((1, (B[0] * m / U + B[1] / U) / 2), r"-2504.56", pos="right", color="series1", size="footnotesize")
