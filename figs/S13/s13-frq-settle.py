"""S13, Chapter 8, fig:frq-settle. The relative frequency of heads after each toss, for Mai's 200 tosses and Leo's 200
tosses of a coin. The tosses come from a fixed seed, so the figure and the numbers of the text agree."""

import random
from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13 import plane
from _s13p import running


def tosses(seed):
    r = random.Random(seed)
    return [1 if r.random() < 0.5 else 0 for _ in range(200)]


MAI, LEO = tosses(4), tosses(2)


@figure("s13-frq-settle", size=(FULL, 2.2), alt="A graph of the relative frequency of heads against the number of tosses, from 1 to 200. Mai's line, solid, starts high and jumps a lot in the first 20 tosses, then stays near one half and ends at 0.51. Leo's line, dashed, starts low, stays below one half for a long time and ends at 0.49. A dashed line marks one half.")
def settle(c):
    for xs, want in ((MAI, {10: 7, 20: 12, 50: 24, 100: 54, 200: 102}), (LEO, {10: 3, 20: 8, 50: 21, 100: 41, 200: 98})):
        assert {n: sum(xs[:n]) for n in want} == want
    P = plane(c, 0, 200, 0, 1, ux=0.024, uy=1.6, xstep=25, ystep=Fraction(1, 4), xevery=2, yevery=2,
              names=(" ", "relative frequency"), at=(0.6, 0.0))
    c.text(P((100, -0.1)), "number of tosses", pos="below", size="footnotesize")
    c.path([P((0, 0.5)), P((200, 0.5))], color="ink", width=0.6, dash="dashed")
    for xs, col, dash, name, pos in ((MAI, "accent", None, r"\text{Mai}", "above right"),
                                     (LEO, "ink", "dashed", r"\text{Leo}", "below right")):
        rf = running(xs)
        c.path([P((n, r)) for n, r in enumerate(rf, start=1)], color=col, width=0.9, dash=dash)
        c.label(P((200, rf[-1])), name, pos=pos, size="scriptsize", gap=2)
