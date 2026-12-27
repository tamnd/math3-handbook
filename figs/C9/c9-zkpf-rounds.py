"""C9, Chapter 9, fig:zkpf-rounds. The soundness error against the number of rounds, on a scale of powers of 2.

One round of the proof for a 3-coloring of the Petersen graph, with 15 edges, has soundness error 14/15; one round of
the proof for graph isomorphism has error 1/2. After k rounds the errors are (14/15)^k and 2^-k. The vertical axis is
log_2 of the error, so both are lines. The program asserts with exact fractions that (14/15)^402 < 2^-40 <= (14/15)^401
and that 2^-40 is reached after 40 rounds of the other proof, and also the 201 rounds for 2^-20.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

E = 15
assert Fraction(E - 1, E) ** 402 < Fraction(1, 2 ** 40) <= Fraction(E - 1, E) ** 401
assert Fraction(E - 1, E) ** 201 < Fraction(1, 2 ** 20) <= Fraction(E - 1, E) ** 200
SLOPE = math.log2((E - 1) / E)
assert abs(SLOPE + 0.0995357) < 1e-6

ALT = ("A plot of log base 2 of the soundness error against the number of rounds, from 0 to 450 rounds and from 0 down "
       "to minus 45. A steep line for the proof for graph isomorphism reaches minus 40 at 40 rounds. A shallow line "
       "for the 3-coloring proof of the Petersen graph reaches minus 40 at 402 rounds. A dashed horizontal line marks "
       "minus 40.")


@figure("c9-zkpf-rounds", size=(5.0, 2.1), aspect="auto", alt=ALT)
def rounds(c):
    c.view(-40, 470, -50, 6)
    c.segment((0, 0), (450, 0), width=style.AXIS)
    c.segment((0, 0), (0, -45), width=style.AXIS)
    for k in (0, 100, 200, 300, 400):
        c.segment((k, 0), (k, 1.2), width=style.AXIS)
        c.label((k, 0), str(k), pos="above", size="footnotesize", gap=3)
    for y in (0, -10, -20, -30, -40):
        c.segment((-5, y), (0, y), width=style.AXIS)
        c.label((-5, y), str(y), pos="left", size="footnotesize", gap=2)
    c.label((455, 0), "k", pos="right", size="footnotesize")
    c.label((0, -46), r"\log_2(\text{error})", pos="below", size="footnotesize", gap=2)
    c.segment((0, -40), (450, -40), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0, 0), (45, -45), color="ink", width=style.CURVE)
    c.segment((0, 0), (450, 450 * SLOPE), color="accent", width=style.CURVE)
    c.point((40, -40), r=1.8)
    c.label((40, -40), "40", pos="below right", size="footnotesize", gap=3)
    c.point((402, 402 * SLOPE), r=1.8, color="accent")
    c.label((402, 402 * SLOPE), "402", pos="below left", size="footnotesize", gap=3)
    c.text((42, -33), "isomorphism, 1/2 per round", pos="right", size="footnotesize")
    c.text((230, -12), "Petersen coloring, 14/15 per round", pos="right", size="footnotesize")
