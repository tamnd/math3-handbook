"""G5, Chapter 2, fig:fgrp-associativity. The reparametrization square between (f g) h and f (g h).

On the bottom side the path (f . g) . h runs f on [0, 1/4], g on [1/4, 1/2] and h on [1/2, 1]. On the top side
f . (g . h) runs f on [0, 1/2], g on [1/2, 3/4] and h on [3/4, 1]. The slanted segments join 1/4 to 1/2 and 1/2 to
3/4. The program checks that the reparametrization phi, which is linear on [0, 1/4], [1/4, 1/2] and [1/2, 1], maps
these pieces onto [0, 1/2], [1/2, 3/4] and [3/4, 1], so that f . (g . h) composed with phi is (f . g) . h.
"""

from mhb.figlib import WIDE, figure


def phi(s):
    if s <= 0.25:
        return 2 * s
    if s <= 0.5:
        return s + 0.25
    return (s + 1) / 2


assert (phi(0), phi(0.25), phi(0.5), phi(1)) == (0, 0.5, 0.75, 1)

ALT = ("A square cut into three pieces by two slanted segments. The bottom side is divided at one quarter and one "
       "half, the top side at one half and three quarters. The pieces are marked f, g and h from left to right.")


@figure("g5-fgrp-associativity", size=(WIDE * 0.8, 2.1), alt=ALT)
def plot(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent")
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
    c.segment((0.25, 0), (0.5, 1), color="accent", width=1.1)
    c.segment((0.5, 0), (0.75, 1), color="accent", width=1.1)
    for x, lab in ((0.25, r"\tfrac14"), (0.5, r"\tfrac12")):
        c.label((x, 0), lab, pos="below", size="footnotesize")
    for x, lab in ((0.5, r"\tfrac12"), (0.75, r"\tfrac34")):
        c.label((x, 1), lab, pos="above", size="footnotesize")
    c.label((0.18, 0.5), "f", pos="center")
    c.label((0.5, 0.5), "g", pos="center")
    c.label((0.8, 0.5), "h", pos="center")
    c.label((1, 0), r"(f \cdot g) \cdot h", pos="below right", size="footnotesize")
    c.label((1, 1), r"f \cdot (g \cdot h)", pos="above right", size="footnotesize")
