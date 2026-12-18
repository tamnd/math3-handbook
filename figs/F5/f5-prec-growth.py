"""F5, Chapter 3, fig:prec-growth. The rows n -> A(m, n) for m <= 3, on a scale of log_2.

Row 0 is n + 1, row 1 is n + 2, row 2 is 2n + 3, row 3 is 2^(n+3) - 3, which is a line of slope 1 on this scale. Row
4 leaves the figure at once: A(4, 0) = 13 and A(4, 1) = 65 533, near 16 on the scale. The program computes the rows by
the equations (f5kit.ack) and checks the closed forms for n <= 12.
"""

import math

from f5kit import ack

from mhb.figlib import FULL, figure

NS = list(range(13))
ROWS = {m: [ack(m, n) for n in NS] for m in range(4)}
assert ROWS[3][12] == 2 ** 15 - 3 and ROWS[2][12] == 27 and ack(4, 1) == 65533

ALT = ("A plot of log base 2 of A(m, n) against n from 0 to 12, for m = 0, 1, 2, 3. Rows 0, 1 and 2 rise slowly to "
       "below 5; row 3 is nearly a straight line from about 2.3 to 15. Two points for row 4 at n = 0 and 1, at "
       "heights 3.7 and 16, with an arrow up at n = 2.")


@figure("f5-prec-growth", size=(FULL, 2.6), alt=ALT)
def growth(c):
    sx, sy = 0.4, 0.12
    c.axes(0, 12 * sx + 0.2, 0, 17 * sy, xlabel="n", ylabel=r"\log_2 A(m, n)", xticks=[k * 2 * sx for k in range(7)],
           xticklabels=[str(2 * k) for k in range(7)], yticks=[k * 4 * sy for k in range(5)],
           yticklabels=[str(4 * k) for k in range(5)], zero="")
    cols = {0: "muted", 1: "muted", 2: "ink", 3: "accent"}
    for m in range(4):
        pts = [(n * sx, math.log2(ROWS[m][n]) * sy) for n in NS]
        c.path(pts, color=cols[m], width=0.9)
        for p in pts:
            c.point(p, color=cols[m], r=1.1)
        if m != 0:  # the rows m = 0 and m = 1 end 0.01 apart, so they share one label
            c.label((pts[-1][0], pts[-1][1] + {1: -0.05, 2: 0.07, 3: 0}[m]), "m = 0, 1" if m == 1 else f"m = {m}",
                    pos="right", size="footnotesize", color=cols[m])
    for n in (0, 1):
        c.point((n * sx, math.log2(ack(4, n)) * sy), color="accent", r=1.6, hollow=True)
    c.label((1 * sx, math.log2(65533) * sy), r"A(4, 1) = 65\,533", pos="right", size="footnotesize",
            color="accent")
    c.arrow((2 * sx, 1.7 * sy * 10), (2 * sx, 2.15), color="accent")
    c.label((2 * sx, 2.15), r"A(4, 2) = 2^{65536} - 3", pos="right", size="footnotesize", color="accent")
