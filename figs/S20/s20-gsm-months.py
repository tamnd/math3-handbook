"""S20, Chapter 5, fig:gsm-months (05-gsm-how-long.md).

A debt of 3000 at 1.5 % a month. For each monthly payment P = 50, 55, ..., 200 the number of payments is found by
running the debt month by month (B -> 1.015 B - P until B <= 0), and it agrees with the ceiling of
-log(1 - 45/P) / log(1.015) from Proposition gsm-how-many. One dot per payment; the dots for 50, 60 and 100
(155, 94 and 41 months) are marked. The dashed vertical line is at 45, the interest of one month: no payment at
or below it clears the debt.
"""
import math

from mhb.figlib import FULL, figure

L, i = 3000, 0.015


def months(P):
    B, m = L, 0
    while B > 1e-9:
        B = B * (1 + i) - P
        m += 1
    return m


pays = list(range(50, 201, 5))
N = {P: months(P) for P in pays}
assert all(N[P] == math.ceil(-math.log(1 - i * L / P) / math.log(1 + i)) for P in pays)
assert (N[50], N[60], N[100], N[200]) == (155, 94, 41, 18) and round(i * L, 9) == 45


@figure("s20-gsm-months", size=(FULL * 0.9, 2.3), aspect="auto", alt="Axes with the monthly payment from 0 to 200 and the number of months from 0 to 160. A dashed vertical line stands at 45. The dots start high near the line, at 155 months for a payment of 50, fall fast to 94 months at 60 and 41 months at 100, and then slowly to 18 months at 200.")
def months_fig(c):
    c.axes(0, 205, 0, 165, xlabel="P", ylabel=r"\text{months}", xticks=[45, 50, 100, 150, 200],
           xticklabels=["45", "", "100", "150", "200"], yticks=[40, 80, 120, 160])
    c.path([(45, 0), (45, 165)], color="muted", dash="dashed", width=0.7)
    for P in pays:
        c.point((P, N[P]), r=1.6)
    for P, pos in ((50, "right"), (60, "right"), (100, "above right")):
        c.point((P, N[P]), r=2.0, color="accent")
        c.label((P, N[P]), f"({P},\\ {N[P]})", pos=pos, size="scriptsize", color="accent")
