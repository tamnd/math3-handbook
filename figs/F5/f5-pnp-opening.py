"""F5, Chapter 14, fig:pnp-opening. The bridge from computability to complexity.

Two columns of boxes joined by lines: the decidable sets and P, the c.e. sets and NP, the halting set K and SAT,
many-one reductions and reductions in polynomial time. The figure has no numbers to check; the pairs are those of
@sec:pnp-link-classes, and the program checks that each row has a box on both sides.
"""

from f5kit import box

from mhb.figlib import FULL, figure

PAIRS = [
    ("decidable sets", "P"),
    ("c.e. sets", "NP"),
    ("the halting set $K$", "SAT"),
    ("many-one reductions", "reductions in polynomial time"),
]
assert len(PAIRS) == 4 and all(a and b for a, b in PAIRS)

ALT = ("Two columns of four boxes, computability on the left and complexity on the right, joined row by row by "
       "lines: decidable sets with P, c.e. sets with NP, the halting set K with SAT, many-one reductions with "
       "reductions in polynomial time.")

LX0, LX1, RX0, RX1, H, GAP = 0.0, 2.4, 3.8, 6.2, 0.36, 0.5


@figure("f5-pnp-opening", size=(FULL, 2.0), alt=ALT)
def opening(c):
    c.view(-0.1, 6.3, -0.1, 2.3)
    c.text(((LX0 + LX1) / 2, 2.15), "computability", size="small")
    c.text(((RX0 + RX1) / 2, 2.15), "complexity", size="small")
    for i, (a, b) in enumerate(PAIRS):
        y = 1.6 - i * GAP
        box(c, LX0, y, LX1, y + H, a, size="footnotesize")
        box(c, RX0, y, RX1, y + H, b, accent=True, size="footnotesize")
        c.segment((LX1, y + H / 2), (RX0, y + H / 2), color="muted", width=0.6)
