"""N2, Chapter 13, fig:green-cancellation.

An L-shaped region D cut into the rectangles D_1 = [0, 1] x [0, 2.5] and D_2 = [1, 3] x [0, 1] by the dashed segment
from (1, 0) to (1, 1). The boundary of D_1 runs up the segment and the boundary of D_2 runs down it. The outer arrows
form the boundary of D.

The method: the program writes the counterclockwise boundaries of D_1 and D_2 as lists of directed pieces, checks
that the piece of D_1 on the segment is the reverse of the piece of D_2, and checks that the remaining pieces have
the signed area 4.5 of D.
"""

from mhb.figlib import figure

D1 = [(0, 0), (1, 0), (1, 1), (1, 2.5), (0, 2.5)]
D2 = [(1, 0), (3, 0), (3, 1), (1, 1)]
D = [(0, 0), (1, 0), (3, 0), (3, 1), (1, 1), (1, 2.5), (0, 2.5)]


def pieces(poly):
    return [(poly[k], poly[(k + 1) % len(poly)]) for k in range(len(poly))]


def signed(poly):
    return sum(p[0] * q[1] - q[0] * p[1] for p, q in pieces(poly)) / 2


CUT_UP = ((1, 0), (1, 1))
CUT_DOWN = ((1, 1), (1, 0))
assert CUT_UP in pieces(D1) and CUT_DOWN in pieces(D2)
assert set(pieces(D1)) - {CUT_UP} | set(pieces(D2)) - {CUT_DOWN} == set(pieces(D))
assert signed(D1) == 2.5 and signed(D2) == 2 and signed(D) == 4.5
ALT = ("An L-shaped region: a tall rectangle D1 on the left and a wide rectangle D2 on the lower right, joined along "
       "a dashed vertical segment. Next to the dashed segment, an arrow on the D1 side points up and an arrow on the "
       "D2 side points down. Arrows on the outer edges run counterclockwise around the whole L.")


@figure("n2-green-cancellation", size=(3.2, 2.4), alt=ALT)
def cancellation(c):
    c.region(D1, color="series1", k=0.85)
    c.region(D2, color="series2", k=0.85)
    c.polygon(D, color="ink", width=1.2)
    c.segment((1, 0), (1, 1), color="ink", width=0.8, dash="dashed")
    c.arrow((0.88, 0.3), (0.88, 0.7), color="series1", width=1.1)
    c.arrow((1.12, 0.7), (1.12, 0.3), color="series2", width=1.1)
    for p, q in pieces(D):
        if (p, q) == ((1, 1), (1, 2.5)):
            p = (1, 1.4)
        u = (0.45 * p[0] + 0.55 * q[0], 0.45 * p[1] + 0.55 * q[1])
        v = (0.4 * p[0] + 0.6 * q[0], 0.4 * p[1] + 0.6 * q[1])
        c.arrow(u, v, color="ink", width=1.2)
    c.label((0.5, 1.6), "D_1", pos="center")
    c.label((2.1, 0.5), "D_2", pos="center")
