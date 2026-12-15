"""P1, Chapter 3, fig:rv-cantor. The Cantor function, a continuous distribution function with no density.

F is 1/2 on [1/3, 2/3], 1/4 on [1/9, 2/9], 3/4 on [7/9, 8/9], and so on: on each middle third removed at step n it is
constant. The program builds the graph from the self-similar rule F(x/3) = F(x)/2 and F((2 + x)/3) = (1 + F(x))/2 to
depth 8, checks the plateaus, and checks that the removed intervals have total length 1 - (2/3)^8.
"""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure

DEPTH = 8


def graph(a, b, fa, fb, d):
    """The points of the graph over [a, b], where F goes from fa to fb."""
    if d == 0:
        return [(a, fa), (b, fb)]
    m = (fa + fb) / 2
    t = (b - a) / 3
    return graph(a, a + t, fa, m, d - 1) + graph(a + 2 * t, b, m, fb, d - 1)


PTS = graph(Fr(0), Fr(1), Fr(0), Fr(1), DEPTH)
VAL = dict(PTS)
assert VAL[Fr(1, 3)] == Fr(1, 2) and VAL[Fr(2, 3)] == Fr(1, 2)
assert VAL[Fr(1, 9)] == Fr(1, 4) and VAL[Fr(8, 9)] == Fr(7, 8) - Fr(1, 8)
kept = sum(PTS[k + 1][0] - PTS[k][0] for k in range(0, len(PTS), 2))
assert kept == Fr(2, 3) ** DEPTH

ALT = ("A staircase graph on the unit square that rises from (0, 0) to (1, 1). It has a flat step at height 1/2 over "
       "[1/3, 2/3], flat steps at 1/4 and 3/4 over [1/9, 2/9] and [7/9, 8/9], and ever smaller steps between them. "
       "The graph has no jumps.")

H = 2.4


@figure("p1-cantor-function", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def cantor(c):
    c.axes(0, 1.08, 0, H, xlabel="x", ylabel="F(x)", xticks=[1 / 3, 2 / 3, 1], xticklabels=[r"\tfrac13", r"\tfrac23", "1"],
           yticks=[H / 4, H / 2, 3 * H / 4, H], yticklabels=[r"\tfrac14", r"\tfrac12", r"\tfrac34", "1"],
           origin=(0, 0), over=0.12)
    c.curve([(float(x), H * float(y)) for x, y in PTS], color="accent")
    c.helper((0, H / 2), (1 / 3, H / 2))
    c.helper((1, 0), (1, H))
