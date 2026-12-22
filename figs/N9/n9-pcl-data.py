"""N9, Chapter 1, fig:pcl-data. Where the data are given for the Laplace, heat and wave equations.

Thick lines carry data. (a) One condition on the whole boundary of a region. (b) and (c) The strip over an interval:
one condition on each side, and at t = 0 one function for the heat equation and two for the wave equation. The number
of functions at t = 0 is the order of the equation in t; the program checks these two numbers.
"""

import math

from mhb.figlib import FULL, figure

ORDER_IN_T = {"heat": 1, "wave": 2}
INITIAL = {"heat": ["u"], "wave": ["u", "u_t"]}
assert all(len(INITIAL[k]) == ORDER_IN_T[k] for k in INITIAL)

BLOB = []
for i in range(181):
    a = 2 * math.pi * i / 180
    r = 1 + 0.10 * math.cos(2 * a) + 0.08 * math.sin(3 * a)
    BLOB.append((1.05 * r * math.cos(a), 0.95 + 0.82 * r * math.sin(a)))
assert math.dist(BLOB[0], BLOB[-1]) < 1e-12

ALT = ("Three panels. Left: a region with its whole boundary drawn thick and marked u. Middle: a strip over an interval "
       "with the time going up; the bottom and the two sides are thick and each is marked u, and the top is open. "
       "Right: the same strip, with u and u_t at the bottom.")


@figure("n9-pcl-data", size=(FULL * 0.95, 1.75), panels=3, share=False, aspect="equal", alt=ALT)
def data(one, two, three):
    for c in (one, two, three):
        c.view(-1.6, 1.6, -0.5, 2.15)
    one.region(BLOB, color="accent")
    one.path(BLOB, color="accent", width=1.8)
    one.label((0, 0.95), r"\Delta u = 0", pos="center", size="footnotesize")
    one.label(BLOB[20], "u", pos="above right", size="footnotesize", gap=4)
    one.caption = "(a) Laplace"
    for c, name, eq, cap in ((two, "heat", r"u_t = u_{xx}", "(b) heat"), (three, "wave", r"u_{tt} = u_{xx}", "(c) wave")):
        c.region([(-1, 0), (1, 0), (1, 1.8), (-1, 1.8)], color="accent")
        c.path([(-1, 1.8), (-1, 0), (1, 0), (1, 1.8)], color="accent", width=1.8)
        c.label((0, 0.95), eq, pos="center", size="footnotesize")
        c.label((0, 0), ",\\ ".join(INITIAL[name]), pos="below", size="footnotesize", gap=4)
        c.label((-1, 0.95), "u", pos="left", size="footnotesize", gap=4)
        c.label((1, 0.95), "u", pos="right", size="footnotesize", gap=4)
        c.caption = cap
    two.arrow((-1.35, 1.35), (-1.35, 2.0), color="ink", width=0.5)
    two.label((-1.35, 1.6), "t", pos="left", size="footnotesize", gap=2)
    three.arrow((-1.35, 1.35), (-1.35, 2.0), color="ink", width=0.5)
    three.label((-1.35, 1.6), "t", pos="left", size="footnotesize", gap=2)
