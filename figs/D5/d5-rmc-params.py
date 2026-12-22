"""D5, Chapter 9, fig:rmc-params. The table of the parameters of RM(r, m) for m <= 6.

The program computes k as a sum of binomial coefficients and checks the dual codes and the (u, u + v) recursion.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

M = 6
PAR = {(r, m): (2**m, sum(comb(m, i) for i in range(r + 1)), 2 ** (m - r)) for m in range(M + 1) for r in range(m + 1)}
for (r, m), (n, k, d) in PAR.items():
    if r < m:
        assert k + PAR[m - r - 1, m][1] == n
    if 1 <= r < m:
        (n1, k1, d1), (_, k2, d2) = PAR[r, m - 1], PAR[r - 1, m - 1]
        assert (n, k, d) == (2 * n1, k1 + k2, min(2 * d1, d2))
assert PAR[1, 5] == (32, 6, 16) and PAR[2, 5] == (32, 16, 8)

ALT = ("A table with the orders r from 0 to 6 as columns and m from 0 to 6 as rows. The cell for r and m with r at most "
       "m has the parameters of the Reed-Muller code, for example [32,6,16] for r = 1 and m = 5. The column r = 1 is "
       "shaded.")


@figure("d5-rmc-params", size=(FULL, 2.5), alt=ALT)
def draw(c):
    w, h = 2.6, 0.9
    for r in range(M + 1):
        c.label(((r + 0.5) * w, 0.45), f"r = {r}", pos="center", size="scriptsize", gap=0)
    for m in range(M + 1):
        y = -h * m
        c.label((-0.15, y - h / 2), f"m = {m}", pos="left", size="scriptsize", gap=0)
        for r in range(m + 1):
            x = r * w
            c.polygon([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], color="muted", width=0.4,
                      fill=tint("accent", 0.75) if r == 1 else "white")
            c.label((x + w / 2, y - h / 2), "[%d, %d, %d]" % PAR[r, m], pos="center", size="scriptsize", gap=0)
