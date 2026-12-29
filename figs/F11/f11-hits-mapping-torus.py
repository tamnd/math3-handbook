"""F11, Chapter 6, fig:hits-mapping-torus. The total space of P_(X, e) for X = Fin(5) and sigma = (0 1)(2 3 4).

The circle is cut open at base: the bottom line runs from base to base along loop. Over each end stands the fiber
Fin(5), five points in a column. A strand goes from the point x of the left column to the point sigma(x) of the
right column, since going once around the circle carries x to sigma(x). The two columns are the same fiber, so the
strands close up. On the right the result: a circle through 0 and 1 and a circle through 2, 3 and 4, in the colors
of their strands. The program computes the cycles of sigma, checks that they are {0, 1} and {2, 3, 4}, colors each
strand by its cycle, and checks that each small circle carries the points of one cycle in the order of sigma.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 4.6, 2.5
SIGMA = [1, 0, 3, 4, 2]
assert sorted(SIGMA) == list(range(5))


def cycles(perm):
    seen, out = set(), []
    for s in range(len(perm)):
        if s not in seen:
            cyc, x = [], s
            while x not in seen:
                seen.add(x)
                cyc.append(x)
                x = perm[x]
            out.append(cyc)
    return out


CYC = cycles(SIGMA)
assert CYC == [[0, 1], [2, 3, 4]]
COLOR = {x: "series%d" % (k + 1) for k, cyc in enumerate(CYC) for x in cyc}
XA, XB, YB = 0.75, 2.35, 0.3
Y = {x: 0.7 + 0.35 * x for x in range(5)}
STRANDS = [((XA, Y[x]), (XB, Y[SIGMA[x]]), COLOR[x]) for x in range(5)]
for x in range(5):
    assert COLOR[x] == COLOR[SIGMA[x]]          # a strand stays in its cycle
CENTERS, RADII = [np.array([3.35, 1.45]), np.array([4.1, 1.45])], [0.28, 0.38]
assert CENTERS[1][0] - CENTERS[0][0] > RADII[0] + RADII[1] + 0.05
RING = {}
for k, cyc in enumerate(CYC):
    n = len(cyc)
    for m, x in enumerate(cyc):
        a = math.pi / 2 - 2 * math.pi * m / n
        RING[x] = (CENTERS[k] + RADII[k] * np.array([math.cos(a), math.sin(a)]), a)
for cyc in CYC:                                  # going around a small circle follows sigma
    for m, x in enumerate(cyc):
        assert SIGMA[x] == cyc[(m + 1) % len(cyc)]
ALT = ("A horizontal line at the bottom from base to base, named loop. Over each end a column of five points 0 to 4. "
       "Lines go from each point x on the left to the point sigma of x on the right: 0 to 1 and 1 to 0 in one color, "
       "2 to 3, 3 to 4 and 4 to 2 in another color. On the right, a small circle through 0 and 1 and a larger "
       "circle through 2, 3 and 4, in the same two colors.")


@figure("f11-hits-mapping-torus", size=(W, H), alt=ALT)
def torus(c):
    c.view(0, W, 0, H)
    for xc in (XA, XB):
        c.path([(xc, Y[0] - 0.2), (xc, Y[4] + 0.2)], color="muted", width=0.4, dash="dashed")
    for p, q, col in STRANDS:
        c.path([p, q], color=col, width=1.0)
    for x in range(5):
        c.point((XA, Y[x]), str(x), pos="left", size="footnotesize")
        c.point((XB, Y[x]), str(x), pos="right", size="footnotesize")
    c.path([(XA, YB), (XB, YB)], color="ink", width=0.6, arrow="->")
    c.point((XA, YB), r"\mathrm{base}", pos="left", size="footnotesize")
    c.point((XB, YB), r"\mathrm{base}", pos="right", size="footnotesize")
    c.label(((XA + XB) / 2, YB), r"\mathrm{loop}", pos="below", size="footnotesize")
    c.label((XA, Y[4] + 0.2), r"X", pos="above", size="footnotesize")
    c.label((XB, Y[4] + 0.2), r"X", pos="above", size="footnotesize")
    for k, cyc in enumerate(CYC):
        c.circle(CENTERS[k], RADII[k], color="series%d" % (k + 1), width=1.0)
        for x in cyc:
            p, a = RING[x]
            c.point(p, str(x), pos=math.degrees(a), size="footnotesize")
