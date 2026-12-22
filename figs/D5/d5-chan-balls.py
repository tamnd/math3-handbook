"""D5, Chapter 1, fig:chan-balls. Disjoint balls of radius t around codewords at distance at least 2t + 1.

A schematic picture in the plane, with t = 1: five codewords are placed so that any two are at least 2t + 1 = 3
apart, and each gets a disc of radius t. The program checks the distances, so the discs are disjoint, as in the
proof of thm:chan-correct-detect. A received word y lies at distance 0.8 <= t from the codeword c that was sent, so
it is in the disc of c and outside every other disc. The grey rectangle stands for the other words of A^n.
"""

from math import dist

from mhb.figlib import FULL, figure

T = 1.0
CODE = [(1.6, 1.5), (4.8, 1.9), (8.2, 1.6), (3.1, -1.2), (6.5, -1.1)]
C = CODE[1]
Y = (C[0] + 0.55, C[1] - 0.58)
assert all(dist(p, q) >= 2 * T + 1 for i, p in enumerate(CODE) for q in CODE[i + 1:])
assert dist(Y, C) <= T and all(dist(Y, p) > T for p in CODE if p != C)

ALT = ("A grey rectangle with five white discs of equal radius t inside it, far apart from each other. A dot at the "
       "center of each disc is a codeword. In the upper middle disc, a short arrow goes from the codeword c to a "
       "received word y that lies inside the same disc. A segment between two centers is marked as at least 2t + 1, "
       "and a radius of one disc is marked t.")


@figure("d5-chan-balls", size=(FULL, 2.2), alt=ALT)
def balls(c):
    c.region([(-0.2, -2.6), (9.8, -2.6), (9.8, 3.3), (-0.2, 3.3)], color="muted", k=0.82)
    for p in CODE:
        c.circle(p, T, color="ink", width=0.8, fill="white")
        c.point(p, color="accent")
    c.label(C, "c", pos="above left", size="footnotesize")
    c.arrow(C, Y, color="ink", width=0.8)
    c.point(Y, "y", pos="above", hollow=True, size="footnotesize")
    a, b = CODE[3], CODE[4]
    c.segment(a, b, color="muted", dash="dashed", width=0.6)
    c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), r"\ge 2t + 1", pos="below", size="footnotesize")
    p = CODE[2]
    c.segment(p, (p[0] + T, p[1]), color="ink", width=0.6)
    c.label((p[0] + T / 2, p[1]), "t", pos="above", size="footnotesize")
