"""G12, Chapter 4, fig:lcor-cover.

(a) The line as a helix over the circle. (b) The kernel 2 pi Z on the line, with the lift of a loop that runs twice around the
circle and then of a loop that runs once in the other sense.

The program lifts the two loops from sample points and checks that the lift ends at 4 pi and then at 2 pi.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def lift(zs, start):
    """The end of the lift of the path zs of complex numbers of size 1, from the number start over zs[0]."""
    for a, b in zip(zs[:-1], zs[1:]):
        start += cmath.phase(b / a)
    return start


loop = lambda k: [cmath.exp(2j * math.pi * k * t) for t in np.linspace(0, 1, 60)]
first = lift(loop(2), 0.0)
assert math.isclose(first, 4 * math.pi) and math.isclose(lift(loop(-1), first), 2 * math.pi)
RISE, LOW = 0.85, -2.0
ALT = ("On the left a helix above a circle. Three points of the helix, marked 0, 2 pi and 4 pi, lie on a vertical dashed line "
       "over the point 1 of the circle. On the right a line with the points 0, 2 pi and 4 pi. An arrow leads from 0 to 4 pi "
       "above the line, and a second arrow leads from 4 pi back to 2 pi below the line.")


@figure("g12-lcor-cover", size=(FULL, 2.4), panels=2, share=False, view=(-35, 22), alt=ALT)
def cover(l, r):
    h = lambda t: (math.cos(t), math.sin(t), RISE * t / (2 * math.pi))
    l.path([(1, 0, LOW), (1, 0, h(4 * math.pi)[2])], color="muted", width=0.5, dash="dashed")
    l.path([(math.cos(t), math.sin(t), LOW) for t in np.linspace(0, 2 * math.pi, 100)], closed=True, color="ink", width=1.1)
    ts = np.linspace(-0.9 * math.pi, 4.9 * math.pi, 330)
    l.path([h(t) for t in ts], color="accent", width=1.3)
    for t, name in ((0, "0"), (2 * math.pi, r"2\pi"), (4 * math.pi, r"4\pi")):
        l.point(h(t), name, pos="below right", gap=3, r=2.0)
    l.point((1, 0, LOW), "1", pos="below right", gap=3, r=2.0)
    l.path([(0, 0, -0.95), (0, 0, -1.6)], color="ink", width=0.8, arrow="->")
    l.label((0, 0, -1.27), "p", pos="left", gap=4)
    r.path([(-0.8, 0), (3.1, 0)], color="ink", width=0.8, arrow="->")
    r.label((3.1, 0), r"\mathbb{R}", pos="above", gap=4)
    r.path([(1.2 - 1.14 * math.cos(t), 0.08 + 0.75 * math.sin(t)) for t in np.linspace(0.05, math.pi - 0.05, 60)],
           color="accent", width=1.4, arrow="->")
    r.path([(1.8 + 0.54 * math.cos(t), -0.10 - 0.5 * math.sin(t)) for t in np.linspace(0.05, math.pi - 0.05, 60)],
           color="ink", width=1.2, dash="dashed", arrow="->")
    r.label((1.2, 0.83), r"\gamma,\ k = 2", pos="above", gap=4, color="accent")
    r.label((1.8, -0.6), r"\delta,\ k = -1", pos="below", gap=4)
    for x, name, pos in ((0, "0", "below"), (1.2, r"2\pi", "below left"), (2.4, r"4\pi", "below right")):
        r.point((x, 0), name, pos=pos, gap=4, r=2.0)
