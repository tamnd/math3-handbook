"""G1, Chapter 1, fig:tsp-sorgenfrey. Half-open intervals and open intervals on the line.

Top: an open interval (a, b) and a point x in it; the half-open interval [x, b) holds x and lies inside (a, b), so every
open set of the standard line is open in the Sorgenfrey line. Bottom: a half-open interval [x, x + e) and an open
interval (a', b') around x; the part (a', x) of the open interval lies outside [x, x + e), so no open interval around x
fits inside [x, x + e), and [x, x + e) is not open in the standard line. The program checks the order of the drawn
end points, a < x < b and a' < x < x + e.
"""

from mhb.figlib import FULL, figure

A, X, B = 0.6, 2.2, 4.0
A2, X2, E, B2 = 1.4, 2.2, 1.3, 2.9
assert A < X < B and A2 < X2 < X2 + E and A2 < X2 < B2 < X2 + E

ALT = ("Two number lines. On the top line an open interval from a to b is drawn with hollow ends, and above it a "
       "half-open interval from x to b, solid at x and hollow at b, lies inside it. On the bottom line a half-open "
       "interval from x to x plus epsilon is drawn, solid at x. A dashed open interval around x starts to the left of "
       "x, and its left part, from a prime to x, sticks out of the half-open interval.")


@figure("g1-tsp-sorgenfrey", size=(FULL, 1.5), alt=ALT)
def sorgenfrey(c):
    y0, y1 = 0.0, -1.5
    for y in (y0, y1):
        c.segment((0, y), (5, y), color="light", width=0.5)
    # top: (a, b) and [x, b)
    c.segment((A, y0), (B, y0), color="ink", width=1.0)
    c.point((A, y0), "a", pos="below", hollow=True)
    c.point((B, y0), "b", pos="below", hollow=True)
    c.segment((X, y0 + 0.4), (B, y0 + 0.4), color="accent", width=1.6)
    c.point((X, y0 + 0.4), color="accent")
    c.point((B, y0 + 0.4), color="accent", hollow=True)
    c.point((X, y0), "x", pos="below")
    c.helper((X, y0), (X, y0 + 0.4))
    # bottom: [x, x + e) and (a', b')
    c.segment((X2, y1), (X2 + E, y1), color="accent", width=1.6)
    c.point((X2, y1), "x", pos="below", color="accent")
    c.point((X2 + E, y1), r"x+\varepsilon", pos="below", color="accent", hollow=True)
    c.segment((A2, y1 + 0.4), (B2, y1 + 0.4), color="ink", width=1.0, dash="dashed")
    c.point((A2, y1 + 0.4), "a'", pos="left", hollow=True)
    c.point((B2, y1 + 0.4), "b'", pos="right", hollow=True)
    c.helper((X2, y1), (X2, y1 + 0.4))
