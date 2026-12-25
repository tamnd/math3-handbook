"""A7, Chapter 8, fig:acmp-inverse-limit. The tower of the rings A/I^n, with the completion on top.

An element of the completion is a point on each floor, and the arrow from each floor to the next lower one carries the
point to the point. The program checks this for the sequence 2, 7, 57, 182 in the tower Z/5^n.
"""

from mhb.figlib import WIDE, figure, tint

SEQ = [2, 7, 57, 182]
assert all(b % 5 ** (n + 1) == a for n, (a, b) in enumerate(zip(SEQ, SEQ[1:])))

ALT = ("Five bars, one above the other. From the bottom they are labeled A/I, A/I^2 and A/I^3, then come dots, and the "
       "top bar is the completion of A. The bars get longer going up. A dot a in the top bar has arrows down through the "
       "dots a_3, a_2 and a_1.")
COL = "accent"
FLOORS = [("A/I", "a_1", 0.0), ("A/I^2", "a_2", 0.7), ("A/I^3", "a_3", 1.4), (r"\hat{A}", "a", 2.55)]
ALT = ALT.replace("Five", "Four")


@figure("a7-acmp-inverse-limit", size=(WIDE * 0.8, 2.5), alt=ALT)
def tower(c):
    for k, (ring, elem, y) in enumerate(FLOORS):
        w = 0.75 + 0.22 * k
        top = k == len(FLOORS) - 1
        c.rounded_rect(-w, y - 0.17, w, y + 0.17, 0.1, color=COL if top else tint(COL, 0.35), width=1.2 if top else 0.7,
                       fill=tint(COL, 0.9))
        c.label((-1.75, y), ring, pos="center", size="footnotesize")
        c.point((0, y), elem, pos="right", color=COL, size="footnotesize", r=2.2)
    for lo, hi in ((0.0, 0.7), (0.7, 1.4)):
        c.arrow((0, hi - 0.08), (0, lo + 0.21), color=COL, width=0.7)
        c.arrow((-1.75, hi - 0.17), (-1.75, lo + 0.19), color="ink", width=0.7)
    for x, d in ((0, 0.08), (-1.75, 0.17)):
        ink = COL if x == 0 else "ink"
        c.arrow((x, 2.55 - d), (x, 2.12), color=ink, width=0.7)
        c.label((x, 1.97), r"\vdots", pos="center", size="footnotesize", color=ink)
        c.arrow((x, 1.8), (x, 1.4 + (0.21 if x == 0 else 0.19)), color=ink, width=0.7)
