"""F5, Chapter 14, fig:pnp-unit-cost. What unit cost hides: Square on the inputs n = 0, ..., 10.

Three rows of points on a logarithmic scale: the unit cost 3n + 4, the binary length 2^n + 1 of the output 2^(2^n),
and the logarithmic cost. The program runs Square with run_ram (the mirror of Run in ram.go) and checks the three
formulas of prop:pnp-unit-cost and the exercise, and the values at n = 10 that the text prints.
"""

import math

from f5pnp import SQUARE, ell, run_ram

from mhb.figlib import FULL, figure

NS = range(11)
RUNS = {n: run_ram(SQUARE, n) for n in NS}
UNIT = {n: RUNS[n][1] for n in NS}
DIGITS = {n: ell(RUNS[n][0]) for n in NS}
LOG = {n: RUNS[n][2] for n in NS}
assert all(RUNS[n][0] == 2 ** 2 ** n for n in NS)
assert all(UNIT[n] == 3 * n + 4 and DIGITS[n] == 2 ** n + 1 for n in NS)
assert all(LOG[n] == 4 * 2 ** n + 6 * n + 3 + sum(ell(j) for j in range(n + 1)) for n in NS)
assert (UNIT[10], DIGITS[10], LOG[10]) == (34, 1025, 4188) and (UNIT[0], DIGITS[0], LOG[0]) == (4, 2, 7)

ALT = ("A plot with n from 0 to 10 across and a logarithmic scale from 1 to 10 000 up. Three rows of points. The "
       "unit cost rises slowly from 4 to 34. The binary length of the output rises from 2 to 1025 and the "
       "logarithmic cost from 7 to 4188, both along straight lines that double with each n.")

SX, SY = 0.45, 0.55


def pt(n, v):
    return (SX * n, SY * math.log10(v))


@figure("f5-pnp-unit-cost", size=(FULL, 2.2), alt=ALT)
def unit_cost(c):
    c.path([pt(0, 1), (SX * 10.6, 0)], color="ink", width=0.4, arrow="->")
    c.path([pt(0, 1), (0, SY * 4.3)], color="ink", width=0.4, arrow="->")
    for n in (0, 2, 4, 6, 8, 10):
        c.tick(pt(n, 1), (0, 1))
        c.label(pt(n, 1), str(n), pos="below", size="scriptsize")
    c.label((SX * 10.6, 0), "n", pos="right", size="footnotesize")
    for e in range(5):
        c.tick(pt(0, 10 ** e), (1, 0))
        c.label(pt(0, 10 ** e), f"10^{{{e}}}", pos="left", size="scriptsize")
    for ys, col, hollow, name in ((UNIT, "ink", True, r"\text{unit cost}"),
                                  (DIGITS, "accent", True, r"\text{digits of the output}"),
                                  (LOG, "accent", False, r"\text{logarithmic cost}")):
        pts = [pt(n, ys[n]) for n in NS]
        c.polyline(pts, color=col, width=0.8)
        for p in pts:
            c.point(p, color=col, r=1.4, hollow=hollow)
        c.label(pts[-1], name, pos="right", size="footnotesize", color=col)
