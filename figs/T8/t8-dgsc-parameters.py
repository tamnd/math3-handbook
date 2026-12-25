"""T8, Chapter 5, fig:dgsc-parameters. The unknowns and the equations for d = 1, k = 1: m = 4, q = n = 8.

The program checks m = 2d + 2, q = 2mk, n = 2mk^2 and q^2 = 2mn, and counts the cells.
"""

from mhb.figlib import figure, tint

D, K = 1, 1
M, Q, N = 2 * D + 2, 2 * (2 * D + 2) * K, 2 * (2 * D + 2) * K * K
assert (M, Q, N) == (4, 8, 8) and Q * Q == 2 * M * N == 64 and M * N == 32

ALT = ("Left: a square of 8 times 8 cells for the unknowns, with a and b from 1 to 8. Right: a rectangle of 8 rows for the orders "
       "r = 0 to 7 and 4 columns for the points l = 1 to 4. The square has 64 cells and the rectangle has 32.")
S = 0.4


@figure("t8-dgsc-parameters", size=(4.8, 2.8), alt=ALT)
def plot(c):
    c.view(-0.7, 7.1, -0.75, 3.95)
    x1 = 4.9
    for x0, cols, col in ((0, Q, "series1"), (x1, M, "series2")):
        for i in range(cols):
            for j in range(8):
                x, y = x0 + S * i, S * j
                c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], fill=tint(col, 0.75), color=col, width=0.4)
    for k in (1, 8):
        c.label((S * (k - 0.5), 0), str(k), pos="below", size="footnotesize")
        c.label((0, S * (k - 0.5)), str(k), pos="left", size="footnotesize")
    c.label((1.6, 0), "a", pos="below", size="footnotesize")
    c.label((0, 1.6), "b", pos="left", size="footnotesize")
    for k in range(1, 5):
        c.label((x1 + S * (k - 0.5), 0), str(k), pos="below", size="footnotesize")
    c.label((x1 + 0.8, -0.33), "l", pos="below", size="footnotesize")
    for r in (0, 7):
        c.label((x1, S * (r + 0.5)), str(r), pos="left", size="footnotesize")
    c.label((x1, 1.6), "r", pos="left", size="footnotesize")
    c.label((1.6, 3.2), r"q^2 = 2mn = 64", pos="above", color="series1", size="footnotesize")
    c.label((x1 + 0.8, 3.2), r"mn = 32", pos="above", color="series2", size="footnotesize")
