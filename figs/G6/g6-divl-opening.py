"""G6, Chapter 5, fig:divl-opening. The divisors of x and y on the surface y^2 = x^5 - 1 of genus 2.

The surface is the outline of two ellipses with a hole in each, as in fig:rsurf-genus. The dashed horizontal line is
the axis of the half turn (x, y) -> (x, -y). It meets the surface in six points: the two ends, and the two ends of
each hole. The point infinity is the right end, and Q_0 to Q_4 are the others. (a) div x: P_+ on the front and P_- on
the back, which the half turn exchanges. (b) div y. The program checks that the six points are fixed, that the half
turn takes P_+ to P_-, and that the degrees 1 + 1 - 2 and 5 - 5 are 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AX, BX, CS = 0.9, 0.55, (-0.725, 0.725)
END = CS[1] + AX
HOLE = 0.4
FIXED = [-END, CS[0] - HOLE, CS[0] + HOLE, CS[1] - HOLE, CS[1] + HOLE, END]
P = (0.0, 0.17, 1)                       # the front is the side 1, the back the side -1


def turn(p):
    return (p[0], -p[1], -p[2])


assert len(FIXED) == 6 and all(turn((x, 0, 0)) == (x, 0, 0) for x in FIXED)
MINUS = turn(P)
assert MINUS == (0.0, -0.17, -1) and 1 + 1 - 2 == 0 and 5 * 1 - 5 == 0

ALT = ("Two panels, each a tinted surface with two holes and a dashed horizontal axis through six dots on it: the two "
       "ends of the surface and the two ends of each hole. (a) The right end, infinity, is a large accent dot marked "
       "minus 2. In the middle a dot P plus is on the front and a hollow dot P minus on the back. (b) Infinity is a "
       "large accent dot marked minus 5, and the other five dots are marked Q 0 to Q 4.")


def outline():
    top = []
    for x in np.linspace(END, -END, 361):
        top.append((x, max(BX * math.sqrt(max(0.0, 1 - ((x - c) / AX) ** 2)) for c in CS)))
    return top + [(x, -y) for x, y in reversed(top)]


def surface(c, pole):
    o = outline()
    c.region(o, color="accent", k=0.88)
    c.path(o, color="ink", width=0.8, closed=True)
    for cx in CS:
        t = np.linspace(math.pi, 2 * math.pi, 60)
        low = [(cx + HOLE * math.cos(s), 0.13 * math.sin(s)) for s in t]
        up = [(x, -y) for x, y in low]
        c.path(low + up[::-1], color="white", width=0.1, closed=True, fill="white")
        c.path(low, color="ink", width=0.8)
        c.path(up, color="ink", width=0.8)
    c.segment((-END - 0.45, 0), (END + 0.6, 0), color="muted", width=0.6, dash="dashed")
    c.point((END, 0), r=2.8, color="accent")
    c.label((END, 0), r"\infty", pos="above right", size="footnotesize", gap=4)
    c.label((END, 0), pole, pos="below right", size="footnotesize", gap=4, color="accent")


@figure("g6-divl-opening", size=(FULL, 1.3), panels=2, share=True, alt=ALT)
def plot(a, b):
    surface(a, "-2")
    for x in FIXED[:-1]:
        a.point((x, 0), r=1.2, color="muted")
    a.point(P[:2], r=2.2)
    a.point(MINUS[:2], r=2.2, hollow=True)
    a.label((0, BX * 0.6), "P_+", pos="above", size="footnotesize")
    a.label((0, -BX * 0.6), "P_-", pos="below", size="footnotesize")
    surface(b, "-5")
    for k, x in enumerate(FIXED[:-1]):
        b.point((x, 0), r=2.2)
        b.label((x, 0), f"Q_{k}", pos=("above left", "above", "above", "above", "above")[k], size="footnotesize",
                gap=4)
