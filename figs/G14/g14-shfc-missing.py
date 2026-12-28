"""G14, Chapter 1, fig:shfc-missing. Two values on the projective line, and the pairs that a function reaches.

The functions on the whole line are the constants c, and they give the pairs (c, c). The program checks with small
numbers that (1, 0) is no such pair and that one more vector is enough to fill the plane.
"""

from mhb.figlib import FULL, figure

P = 7
DIAGONAL = {(c, c) for c in range(P)}
assert (1, 0) not in DIAGONAL
assert len({((c + s) % P, c) for c in range(P) for s in range(P)}) == P * P     # the diagonal and (1, 0) span the plane

ALT = ("Left: a horizontal line with the points 0 and infinity. Above each point a vertical line carries a dot, the "
       "value a over 0 and the lower value b over infinity. Right: a plane with the axes a and b. The diagonal a = b "
       "is drawn thick, and the point (1, 0) lies on the axis a, away from the diagonal.")


@figure("g14-shfc-missing", size=(FULL, 1.75), alt=ALT)
def missing(c):
    c.segment((0, 0), (6, 0), color="ink", width=1.2)
    c.label((6.1, 0), r"\mathbb{P}^1_k", pos="right")
    for x, v, name, value in ((1.1, 2.3, "0", "a"), (4.9, 1.0, r"\infty", "b")):
        c.segment((x, 0), (x, 3.1), color="muted", width=0.6)
        c.point((x, 0), name, pos="below")
        c.point((x, v), value, pos="right", color="accent", r=2.2)
    o, u = (10.2, 0.6), 1.35
    c.arrow((o[0] - 0.9, o[1]), (o[0] + 2.9, o[1]), color="muted", width=0.7)
    c.arrow((o[0], o[1] - 0.9), (o[0], o[1] + 2.6), color="muted", width=0.7)
    c.label((o[0] + 2.95, o[1]), "a", pos="right", color="muted")
    c.label((o[0], o[1] + 2.6), "b", pos="left", color="muted")
    c.segment((o[0] - 0.8, o[1] - 0.8), (o[0] + 2.3, o[1] + 2.3), color="accent", width=1.5)
    c.label((o[0] + 2.3, o[1] + 2.2), "a = b", pos="right", color="accent")
    c.point((o[0] + u, o[1]), "(1, 0)", pos="below", r=2.2)
