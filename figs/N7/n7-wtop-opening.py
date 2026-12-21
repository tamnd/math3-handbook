"""N7, Chapter 7, fig:wtop-opening. The unit vectors e_n of l^2 and their pairings with a fixed vector.

Each e_n has the norm 1, and two different unit vectors are at the distance sqrt(2). For y with y_k = 1/k, which lies
in l^2 since the sum of 1/k^2 is finite, the pairing <e_n, y> = y_n = 1/n tends to 0. The left panel draws e_1, e_4 and
e_16 as single bars on the places 1 to 20. The right panel draws <e_n, y> for n = 1 to 20. The program checks these
values.
"""

import math

from mhb.figlib import FULL, figure

NS = (1, 4, 16)
NMAX = 20


def e(n, k):
    return 1.0 if k == n else 0.0


Y = [1 / k for k in range(1, 10001)]
assert sum(t * t for t in Y) < math.pi ** 2 / 6
for n in range(1, NMAX + 1):
    assert abs(sum(e(n, k) ** 2 for k in range(1, NMAX + 1)) - 1) < 1e-15
    assert abs(sum(e(n, k) * Y[k - 1] for k in range(1, NMAX + 1)) - 1 / n) < 1e-15
    for m in range(1, n):
        d = math.sqrt(sum((e(n, k) - e(m, k)) ** 2 for k in range(1, NMAX + 1)))
        assert abs(d - math.sqrt(2)) < 1e-15

ALT = ("Two panels. Left: on the places 1 to 20, three single bars of height 1, at the places 1, 4 and 16, for the "
       "unit vectors e_1, e_4 and e_16. Right: for n from 1 to 20, dots at the height 1/n for the pairings of e_n with "
       "the vector y with coordinates 1/k. The dots fall towards 0, while a dashed line at height 1 marks the norm "
       "of each e_n.")


@figure("n7-wtop-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(0, NMAX + 0.8, 0, 1.25, xlabel="k", ylabel="", xticks=[1, 4, 8, 12, 16, 20], yticks=[1], over=0.3,
              zero="")
    for i, n in enumerate(NS):
        col = f"series{i + 1}"
        left.segment((n, 0), (n, 1), color=col, width=2.4)
        left.point((n, 1), r=1.3, color=col)
        left.label((n, 1), f"e_{{{n}}}", pos="above", size="scriptsize", color=col, gap=2)
    left.caption = r"$e_1$, $e_4$ and $e_{16}$ in $\ell^2$"
    right.axes(0, NMAX + 0.8, 0, 1.25, xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20], yticks=[0.5, 1],
               over=0.3, zero="")
    right.segment((0, 1), (NMAX + 0.8, 1), color="muted", width=0.5, dash="dashed")
    right.label((15, 1), r"\lVert e_n \rVert = 1", pos="above", size="scriptsize", color="muted", gap=2)
    for n in range(1, NMAX + 1):
        right.point((n, 1 / n), r=1.4, color="series1")
    right.label((4, 1 / 4), r"\langle e_n, y \rangle = 1/n", pos="above right", size="scriptsize",
                color="series1", gap=3)
    right.caption = r"$\langle e_n, y \rangle$ for $y_k = 1/k$"
