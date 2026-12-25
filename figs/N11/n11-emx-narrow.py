"""N11, Chapter 5, fig:emx-narrow. A set between two planes, and the cosine that is positive in a thin strip.

w = cos(2 (x_1 - d/2)) for gamma = 4. The limit is d = pi/2 = 1.571. The program checks that w is positive on [0, d]
for d = 1.2 and that it is negative near both ends for d = 2. It checks that the drawn set lies between the planes.
"""

import math

from mhb.figlib import FULL, figure

GAMMA = 4


def w(d, x):
    return math.cos(math.sqrt(GAMMA) * (x - d / 2))


assert abs(math.pi / math.sqrt(GAMMA) - 1.571) < 5e-4
assert min(w(1.2, 1.2 * i / 100) for i in range(101)) > 0.36
assert w(2, 0) < -0.4 and w(2, 0.2) < 0 and w(2, 0.25) > 0

SHAPE = [(0.5 + 0.42 * math.cos(t) + 0.06 * math.cos(3 * t + 1), 1.0 * math.sin(t) + 0.12 * math.sin(4 * t))
         for t in (math.pi * i / 60 for i in range(120))]
LO, HI = min(x for x, y in SHAPE), max(x for x, y in SHAPE)
assert LO > 0 and HI < 1

ALT = ("(a) Two parallel vertical lines at x_1 = 0 and x_1 = d, and a long shaded set with a curved outline between "
       "them. (b) Two arches with the height 1. The solid one over the interval from 0 to 1.2 is positive up to its "
       "ends. The dashed one over the interval from 0 to 2 falls below the axis near both ends.")


@figure("n11-emx-narrow", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=[0.6, 1], alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.view(-0.35, 1.35, -1.45, 1.3)
    one.polygon(SHAPE, fill="light!45", color="ink", width=1.0)
    for x, text in ((0, "0"), (1, "d")):
        one.segment((x, -1.2), (x, 1.25), color="accent", width=1.3)
        one.label((x, -1.2), text, pos="below", size="footnotesize", gap=3)
    one.label((0.5, 0), "U", pos="center", size="footnotesize")
    two.axes(0, 2.1, -0.6, 1.1, xlabel="", ylabel="w", xticks=[0.5, 1, 1.5, 2], yticks=[-0.5, 0.5, 1], over=0.08)
    two.label((2.18, 0), "x_1", pos="right", gap=2)
    two.path([(2 * i / 100, w(2, 2 * i / 100)) for i in range(101)], color="muted", width=1.3, dash="dashed")
    two.path([(1.2 * i / 100, w(1.2, 1.2 * i / 100)) for i in range(101)], color="accent", width=1.5)
    two.label((0.92, 0.45), "d = 1.2", pos="center", size="footnotesize")
    two.label((1.4, w(2, 1.4)), "d = 2", pos="above right", size="footnotesize", gap=2)
