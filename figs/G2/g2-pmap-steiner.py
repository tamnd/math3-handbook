"""G2, Chapter 9, fig:pmap-steiner. Steiner's construction of a conic.

P and Q lie on an ellipse. For each point X of the ellipse the line PX through P is paired with the line QX through Q.
This pairing of the two pencils is projective (thm:pmap-steiner). The program checks it: the slopes of PX and QX,
read as points of the projective line, are related by a fractional linear map, so the cross ratio of four lines through
P equals that of the four paired lines through Q.
"""

import numpy as np

from mhb.figlib import figure

AX, BX = 1.6, 1.0
P = np.array([-AX, 0.0])
Q = np.array([AX * np.cos(np.radians(70)), BX * np.sin(np.radians(70))])
ANG = (-120, -80, -45, -10, 25, 140, 200)
XS = [np.array([AX * np.cos(np.radians(a)), BX * np.sin(np.radians(a))]) for a in ANG]


def cross_ratio(v):
    """The cross ratio of four directions, from the determinants of pairs."""
    d = lambda x, y: x[0] * y[1] - x[1] * y[0]
    a, b, c, e = v
    return d(c, a) * d(e, b) / (d(c, b) * d(e, a))


assert abs(cross_ratio([X - P for X in XS[:4]]) - cross_ratio([X - Q for X in XS[:4]])) < 1e-9

ALT = ("An ellipse with two marked points P and Q on it. Seven pairs of lines are drawn, one line of each pair "
       "through P and one through Q. The two lines of each pair meet at a point of the ellipse.")


@figure("g2-pmap-steiner", size=(3.6, 2.4), alt=ALT)
def steiner(c):
    t = np.linspace(0, 2 * np.pi, 200)
    c.curve(np.stack([AX * np.cos(t), BX * np.sin(t)], axis=1), color="ink", width=1.2)
    for X in XS:
        c.segment(P, X + 0.18 * (X - P), color="series1", width=0.6)
        c.segment(Q, X + 0.18 * (X - Q), color="series2", width=0.6)
        c.point(X, r=1.3)
    c.point(P, "P", pos="left")
    c.point(Q, "Q", pos="above")
