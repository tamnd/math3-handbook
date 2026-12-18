"""G4, Chapter 6, fig:vbd-trivialization.

Three panels. A line bundle over the interval [0, 3], drawn as the band [0, 3] x R with the fibre over p the vertical
line at p. U_alpha = [0, 2) and U_beta = (1, 3]. (a) The trivialization Phi_alpha reads the height of a point as its
y-coordinate, and marks the heights +-1 (blue). (b) The trivialization Phi_beta reads the height as y / g(p) with
g(p) = 2.1 - 0.5 p, and marks its heights +-1 (orange), the curves y = +-g(p). (c) Over the overlap (1, 2) both marks,
with arrows from the blue mark y = 1 up to the orange mark y = g(p): the point of height 1 in Phi_beta has the height g(p)
in Phi_alpha, so g is the transition function g_{alpha beta}.

The program checks that g has no zero on U_beta, so that each Phi_beta is a linear isomorphism on each fibre, and that
g is not constant on the overlap.
"""

import numpy as np

from mhb.figlib import FULL, figure


def g(p):
    return 2.1 - 0.5 * p


PS = np.linspace(1, 3, 201)
assert min(g(p) for p in PS) > 0.5
assert g(1) - g(2) > 0.4
H = 2.0
ALT = ("Three panels, each a band of vertical line segments over a horizontal interval. On the left, two horizontal "
       "curves at heights one and minus one over the left part. In the middle, two slanted curves that come closer "
       "together over the right part. On the right, over the middle part, both pairs of curves with short vertical arrows "
       "from one curve to the other.")


def band(c, p0, p1, n):
    c.view(-0.2, 3.2, -H - 0.45, H + 0.15)
    c.path([(0, 0), (3, 0)], color="muted", width=0.5)
    for p in np.linspace(p0, p1, n):
        c.path([(p, -H), (p, H)], color="muted", width=0.3)


def marks(c, p0, p1, color, f):
    for sgn in (1, -1):
        c.path([(p, sgn * f(p)) for p in np.linspace(p0, p1, 41)], color=color, width=1.0)


@figure("g4-vbd-trivialization", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def trivialization(a, b, c):
    band(a, 0, 2, 11)
    marks(a, 0, 2, "series1", lambda p: 1.0)
    a.brace((2, -H - 0.1), (0, -H - 0.1), "U_\\alpha")
    a.label((0.15, 1.0), "1", pos="above left", color="series1", size="footnotesize")
    band(b, 1, 3, 11)
    marks(b, 1, 3, "series2", g)
    b.brace((3, -H - 0.1), (1, -H - 0.1), "U_\\beta")
    b.label((1.0, g(1.0)), "1", pos="above left", color="series2", size="footnotesize")
    band(c, 1, 2, 6)
    marks(c, 1, 2, "series1", lambda p: 1.0)
    marks(c, 1, 2, "series2", g)
    for p in np.linspace(1.15, 1.75, 3):
        c.arrow((p, 1.0), (p, g(p)), color="ink", width=0.6)
    c.label((1.0, g(1.0)), "g_{\\alpha\\beta}", pos="left", size="footnotesize")
    c.brace((2, -H - 0.1), (1, -H - 0.1), "U_\\alpha \\cap U_\\beta")
