"""S20, Chapter 5, fig:gsm-opening (index.md).

Sara pays 100 at the end of each month for 120 months at 0.4 % a month. The amount in the plan after k months is
100 * (1.004^k - 1) / 0.004 (Theorem gsm-annuity), drawn as a curve in thousands; the money paid in is the line
100 k. The shaded gap between them is the interest: 3363.20 after 120 months, from a total of 15 363.20.
"""
from mhb.figlib import FULL, figure

i, P, N = 0.004, 100, 120
amount = [P * ((1 + i) ** k - 1) / i for k in range(N + 1)]
paid = [P * k for k in range(N + 1)]
assert round(amount[N], 2) == 15363.20 and paid[N] == 12000 and round(amount[N] - paid[N], 2) == 3363.20
assert all(a >= p for a, p in zip(amount, paid))
X, U = 1 / 12, 1000  # one unit of x is one year, one unit of y is 1000


@figure("s20-gsm-opening", size=(FULL * 0.9, 2.3), aspect="auto", alt="Axes with months from 0 to 120 and money from 0 to 16 000. A straight line rises from 0 to 12 000: the money paid in. A curve starts at the same place and bends upwards to 15 363.20: the amount in the plan. The shaded gap between them is the interest, and it gets wider to the right.")
def opening(c):
    c.axes(0, 10.4, 0, 16.5, xlabel=r"\text{month}", ylabel="", xticks=[2, 4, 6, 8, 10],
           xticklabels=["24", "48", "72", "96", "120"], yticks=[4, 8, 12, 16],
           yticklabels=["4000", "8000", "12\\,000", "16\\,000"])
    top = [(k * X, amount[k] / U) for k in range(N + 1)]
    low = [(k * X, paid[k] / U) for k in range(N + 1)]
    c.region(top + low[::-1], color="series2", k=0.85)
    c.path(low, color="series1", width=1.2)
    c.path(top, color="series2", width=1.4)
    c.point((10, amount[N] / U), color="series2")
    c.point((10, paid[N] / U), color="series1")
    c.text((10.1, amount[N] / U), "in the plan: 15 363.20", pos="right", size="footnotesize", color="series2")
    c.text((10.1, paid[N] / U), "paid in: 12 000", pos="right", size="footnotesize", color="series1")
    c.text((8.95, 11.85), "interest", pos="center", size="scriptsize")
