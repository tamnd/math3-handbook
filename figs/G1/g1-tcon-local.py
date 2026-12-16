"""G1, Chapter 4, fig:tcon-local. The comb space is not locally connected at x = (0, 1/2).

The set N of the points of the comb at distance less than 1/4 from x is drawn in the accent colour: a piece of the
tooth T_0 and pieces of the teeth T_n with 1/n < 1/4. The parts of the teeth outside the disc are grey. The vertical
line at c = 0.183, between 1/6 and 1/5, meets no point of N. The program computes the pieces, checks that each lies in
the disc, and checks that c is not 0 and not 1/n for any n, and that 1/6 < c < 1/5. The picture is scaled by S.
"""

import math

from mhb.figlib import FULL, figure

X0, R, C = (0.0, 0.5), 0.25, 0.183
S = 6.0
assert 1 / 6 < C < 1 / 5 and all(abs(C - 1 / n) > 1e-6 for n in range(1, 1000))
TEETH = [0.0] + [1 / n for n in range(1, 26)]
PIECES = []
for x in TEETH:
    if x < R:
        h = math.sqrt(R * R - x * x)
        PIECES.append((x, 0.5 - h, 0.5 + h))
        assert math.dist((x, 0.5 + 0.999 * h), X0) < R
ALT = ("A dashed circle about a point x on a vertical line at the left. Inside the circle, vertical coloured pieces of "
       "comb teeth at x = 0 and at 1/5, 1/6, 1/7 and so on; outside the circle the teeth continue in grey. A dotted "
       "vertical line labelled c stands between the teeth at 1/6 and 1/5.")


@figure("g1-tcon-local", size=(FULL * 0.75, 2.4), alt=ALT)
def local(c):
    c.view(-1.15 * R * S, 1.5 * R * S, (0.5 - 1.3 * R) * S, (0.5 + 1.3 * R) * S)
    for x in TEETH:
        if x < 1.45 * R:
            c.segment((x * S, (0.5 - 1.25 * R) * S), (x * S, (0.5 + 1.25 * R) * S), color="light", width=0.6)
    for x, y0, y1 in PIECES:
        c.segment((x * S, y0 * S), (x * S, y1 * S), color="accent", width=1.2 if x in (0.0, 0.2, 1 / 6) else 0.6)
    c.circle((0, 0.5 * S), R * S, color="muted", width=0.6, dash="dashed")
    c.segment((C * S, (0.5 - 1.2 * R) * S), (C * S, (0.5 + 1.2 * R) * S), color="ink", width=0.6, dash="dotted")
    c.label((C * S, (0.5 - 1.2 * R) * S), "c", pos="below", size="footnotesize", gap=2)
    c.point((0, 0.5 * S), r=1.8)
    c.label((0, 0.5 * S), "x", pos="left", size="footnotesize", gap=4)
    for n in (4, 5, 6):
        c.label((S / n, (0.5 + 1.25 * R) * S), r"\tfrac1{%d}" % n, pos="above", size="footnotesize", gap=2)
