"""N16, Chapter 2, fig:prc-periods. The period of the cat map on the grid of N x N pixels for 1 <= N <= 300.

The period is the least t >= 1 for which the matrix with the rows (2, 1), (1, 1) has the power t equal to the identity
modulo N. The program checks the periods 15, 96 and 300 for N = 124, 128 and 150, and that the period is at most 3N,
with equality for N = 10, 50 and 250.
"""

from mhb.figlib import FULL, figure

ALT = ("Dots for the period of the cat map against N up to 300. The dots lie on several rays through 0 and in a cloud "
       "near the bottom, all below the line 3N. The points for N = 124, 128 and 150 are marked at the heights 15, 96 "
       "and 300.")


def period(n):
    a, b, c, d, t = 2 % n, 1 % n, 1 % n, 1 % n, 1
    while (a, b, c, d) != (1 % n, 0, 0, 1 % n):
        a, b, c, d, t = (2 * a + c) % n, (2 * b + d) % n, (a + c) % n, (b + d) % n, t + 1
    return t


P = {n: period(n) for n in range(1, 301)}
assert (P[124], P[128], P[150]) == (15, 96, 300)
assert all(P[n] <= 3 * n for n in P) and [n for n in P if P[n] == 3 * n] == [10, 50, 250]


@figure("n16-prc-periods", size=(FULL * 0.95, 2.8), aspect="auto", alt=ALT)
def periods(c):
    c.axes(0, 300, 0, 900, "N", "", xticks=(50, 100, 150, 200, 250, 300), yticks=(150, 300, 450, 600, 750, 900),
           over=12)
    c.segment((0, 0), (300, 900), color="muted", width=0.6, dash="dashed")
    c.label((262, 786), "3N", pos="above left", gap=3)
    for n, p in P.items():
        if n not in (124, 128, 150):
            c.point((n, p), color="accent", r=0.8)
    for n, pos in ((124, "below"), (128, "above left"), (150, "above left")):
        c.point((n, P[n]), color="ink", r=1.8)
    c.label((150, 300), "(150, 300)", pos="above left", size="footnotesize", gap=3, halo=True)
    c.label((128, 96), "(128, 96)", pos="above left", size="footnotesize", gap=3, halo=True)
    c.label((124, 15), "(124, 15)", pos="above left", size="footnotesize", gap=3, halo=True)
