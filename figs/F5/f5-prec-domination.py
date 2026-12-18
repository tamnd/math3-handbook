"""F5, Chapter 3, fig:prec-domination. A primitive recursive function under a row of A.

The factorial n! against the rows A(3, n) = 2^(n+3) - 3 and A(4, n), on a scale of log_2. The factorial stays below
row 3 for n <= 5 and passes it at n = 6 (720 > 509), but it stays below row 4 for every n: A(4, 0) = 13, A(4, 1) =
65 533, and A(4, n) for n >= 2 is a tower above the figure. thm:prec-ackermann-dominates says that each primitive
recursive function lies below some row. The program checks the crossing and the bound for n <= 12.
"""

import math

from f5kit import ack

from mhb.figlib import FULL, figure

NS = list(range(13))
F = [math.factorial(n) for n in NS]
R3 = [ack(3, n) for n in NS]
assert all(F[n] < R3[n] for n in range(6)) and all(F[n] > R3[n] for n in range(6, 13))
assert F[6] == 720 and R3[6] == 509
assert F[0] < ack(4, 0) and F[1] < ack(4, 1) and F[12] < 2 ** 65536 - 3

ALT = ("A plot of log base 2 against n from 0 to 12. The factorial rises along a curve that bends upward to about 29 at "
       "n = 12. Row 3 of A is a straight line from about 2.3 to 15; the factorial crosses it between n = 5 and 6. "
       "Row 4 has points at 3.7 and 16 for n = 0 and 1 and leaves the figure at n = 2.")


@figure("f5-prec-domination", size=(FULL, 2.6), alt=ALT)
def domination(c):
    sx, sy = 0.4, 0.065
    c.axes(0, 12 * sx + 0.2, 0, 31 * sy, xlabel="n", ylabel=r"\log_2", xticks=[k * 2 * sx for k in range(7)],
           xticklabels=[str(2 * k) for k in range(7)], yticks=[k * 8 * sy for k in range(4)],
           yticklabels=[str(8 * k) for k in range(4)], zero="")
    pf = [(n * sx, math.log2(F[n]) * sy) for n in NS]
    p3 = [(n * sx, math.log2(R3[n]) * sy) for n in NS]
    c.path(pf, color="ink", width=1.0)
    c.path(p3, color="muted", width=1.0, dash="dashed")
    for p in pf:
        c.point(p, r=1.1)
    c.label(pf[-1], r"n!", pos="right", size="footnotesize")
    c.label(p3[-1], r"A(3, n)", pos="right", size="footnotesize", color="muted")
    for n in (0, 1):
        c.point((n * sx, math.log2(ack(4, n)) * sy), color="accent", r=1.6)
    c.path([(0, math.log2(13) * sy), (sx, math.log2(65533) * sy)], color="accent", width=1.0)
    c.label((sx, math.log2(65533) * sy), r"A(4, n)", pos="right", size="footnotesize", color="accent")
    c.arrow((2 * sx, 24 * sy), (2 * sx, 31 * sy), color="accent")
    c.label((2 * sx, 31 * sy), r"A(4, 2) = 2^{65536} - 3", pos="right", size="footnotesize", color="accent")
    c.point((6 * sx, math.log2(720) * sy), color="ink", r=1.6, hollow=True)
    c.label((6 * sx, math.log2(720) * sy), r"6! = 720 > A(3, 6) = 509", pos="below right", size="scriptsize")
