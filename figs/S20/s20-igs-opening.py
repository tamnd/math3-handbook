"""S20, Chapter 11, fig:igs-opening (index.md).

Two number lines. (a) From 0.8 to 1 with the points 0.9, 0.99 and 0.999. (b) The part from 0.98 to 1, ten times
larger, with the points 0.99, 0.999 and 0.9999. Each line is drawn 9 units long, so the picture in (b) is the picture
in (a) seen ten times closer. The asserts check that each gap to 1 is one tenth of the gap before.
"""
from fractions import Fraction as Q

from mhb.figlib import FULL, figure

L = 9.0
NINES = [1 - Q(1, 10 ** k) for k in range(1, 5)]
assert NINES == [Q(9, 10), Q(99, 100), Q(999, 1000), Q(9999, 10000)]
assert all((1 - NINES[k + 1]) * 10 == 1 - NINES[k] for k in range(3))


def x_of(v, lo, hi):
    return float((v - lo) / (hi - lo)) * L


@figure("s20-igs-opening", size=(FULL * 0.9, 0.95), panels=2, share=False, aspect="auto", alt="Two number lines. The first runs from 0.8 to 1 and shows 0.9, 0.99 and 0.999; the last two are close to 1. The second runs from 0.98 to 1, ten times larger, and shows 0.99, 0.999 and 0.9999 in the same places.")
def opening(c1, c2):
    for c, lo, pts, names, ends in (
            (c1, Q(8, 10), NINES[:3], ["0.9", "0.99", "0.999"], ["0.8", "1"]),
            (c2, Q(98, 100), NINES[1:], ["0.99", "0.999", "0.9999"], ["0.98", "1"])):
        c.path([(0, 0), (L, 0)], color="ink", width=0.8)
        for x, t in ((0, ends[0]), (L, ends[1])):
            c.tick((x, 0), (0, 1), length=4)
            c.label((x, 0), t, pos="below", size="footnotesize", gap=3, math=False)
        for v, t, pos in zip(pts, names, ["above", "above left", "above right"]):
            x = x_of(v, lo, 1)
            c.point((x, 0), color="accent")
            c.label((x, 0), t, pos=pos, size="footnotesize", math=False)
        z0 = x_of(1 - (1 - lo) / 10, lo, 1)
        assert z0 == L * 0.9
        c.region([(z0, -0.1), (L, -0.1), (L, 0.1), (z0, 0.1)], color="accent", k=0.75)
        c.view(-0.6, L + 0.9, -0.6, 0.6)
