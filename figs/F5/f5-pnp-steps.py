"""F5, Chapter 14, fig:pnp-steps. The steps of three machines for the palindromes on 0^n, 1 <= n <= 64.

Pal with one tape, Pal2 with two tapes, and the one-tape simulation of Pal2 by thm:turm-multitape, run by the
mirrors in f5kit (after examples/F5/tm), on logarithmic axes. The dashed lines n and n^2 show the slopes 1 and 2.
The program checks the counts that the text prints (StepTable in time_test.go) and the formulas of Pal and Pal2.
"""

import math

from f5kit import PAL, PAL2, multi_run, simulate_one_tape, tm_run

from mhb.figlib import FULL, figure

NS = [1, 2, 4, 8, 16, 32, 64]
ONE = {n: len(tm_run(PAL, "q0", "0" * n)) - 1 for n in NS}
TWO = {n: multi_run(PAL2, 2, "copy", "0" * n)[3] for n in NS}
SIM = {n: simulate_one_tape(PAL2, 2, "copy", "0" * n)[1] for n in NS}
assert all(ONE[n] == (n + 1) * (n + 2) // 2 + 1 and TWO[n] == 3 * n + 4 for n in NS)
assert [(ONE[n], TWO[n], SIM[n]) for n in NS] == [(4, 7, 70), (7, 10, 117), (16, 16, 247), (46, 28, 651),
                                                  (154, 52, 2035), (562, 100, 7107), (2146, 196, 26467)]

ALT = ("A plot on logarithmic axes, n from 1 to 64 across and steps from 1 to 100 000 up. Dashed lines n and n "
       "squared. The steps of Pal2 with two tapes rise along a line of slope 1 to 196. The steps of Pal with one "
       "tape rise to 2146, and those of the one-tape simulation of Pal2 to 26 467, both along slope 2.")

SX, SY = 0.75, 0.5


def pt(n, v):
    return (SX * math.log2(n), SY * math.log10(v))


@figure("f5-pnp-steps", size=(FULL, 2.4), alt=ALT)
def steps(c):
    ytop = pt(1, 10 ** 5)[1]
    c.path([pt(1, 1), (SX * 6.4, 0)], color="ink", width=0.4, arrow="->")
    c.path([pt(1, 1), (0, ytop + 0.2)], color="ink", width=0.4, arrow="->")
    for n in NS:
        c.tick(pt(n, 1), (0, 1))
        c.label(pt(n, 1), str(n), pos="below", size="scriptsize")
    c.label((SX * 6.4, 0), "n", pos="right", size="footnotesize")
    for e in range(6):
        c.tick(pt(1, 10 ** e), (1, 0))
        c.label(pt(1, 10 ** e), f"10^{{{e}}}", pos="left", size="scriptsize")
    c.path([pt(1, 1), pt(64, 64)], color="muted", width=0.5, dash="dashed")
    c.path([pt(1, 1), pt(64, 64 ** 2)], color="muted", width=0.5, dash="dashed")
    c.label(pt(32, 32), "n", pos="below right", size="scriptsize", color="muted")
    c.label(pt(32, 32 ** 2), "n^2", pos="above left", size="scriptsize", color="muted")
    for ys, col, hollow, name in ((ONE, "accent", False, r"\text{Pal}"), (TWO, "ink", True, r"\text{Pal2}"),
                                  (SIM, "accent", True, r"\text{simulation of Pal2}")):
        pts = [pt(n, ys[n]) for n in NS]
        c.polyline(pts, color=col, width=0.8)
        for p in pts:
            c.point(p, color=col, r=1.4, hollow=hollow)
        c.label(pts[-1], name, pos="right", size="footnotesize", color=col)
