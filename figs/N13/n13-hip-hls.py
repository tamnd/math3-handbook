"""N13, Chapter 2, fig:hip-hls. The exponents of the Hardy-Littlewood-Sobolev inequality for n = 3 and a = 2.

The bound holds on the open segment 1/q = 1/p - 2/3 with 2/3 < 1/p < 1, from (1, 1/3) to (2/3, 0). The program checks
that p = 6/5 and q = 6 give the marked point (5/6, 1/6), the midpoint of the segment.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

SHIFT = Fr(2, 3)
P = (Fr(5, 6), Fr(1, 6))
assert P[1] == P[0] - SHIFT and 1 / P[0] == Fr(6, 5) and 1 / P[1] == 6
assert P == ((1 + SHIFT) / 2, (1 - SHIFT) / 2)

ALT = ("The unit square with the axes 1/p and 1/q and its dashed diagonal. A solid segment parallel to the diagonal "
       "joins two empty circles at (2/3, 0) and (1, 1/3). A dot at (5/6, 1/6) is marked L^(6/5) to L^6, and the "
       "circle at (1, 1/3) is marked weak.")


@figure("n13-hip-hls", size=(3.1, 2.7), aspect="equal", alt=ALT)
def hls(c):
    c.axes(0, 1, 0, 1, xlabel="", ylabel=r"\frac1q", xticks=[2 / 3, 1], xticklabels=[r"\frac23", "1"],
           yticks=[1 / 3, 1], yticklabels=[r"\frac13", "1"], over=0.15)
    c.label((1.15, 0), r"\frac1p", pos="below right", gap=2)
    c.path([(0, 1), (1, 1), (1, 0)], color="light", width=0.6)
    c.segment((0, 0), (1, 1), color="muted", width=0.7, dash="dashed")
    c.segment((0, 1 / 3), (1, 1 / 3), color="light", width=0.5, dash="dashed")
    c.segment((2 / 3, 0), (1, 1 / 3), color="accent", width=1.4)
    c.point((2 / 3, 0), color="accent", hollow=True, r=2.0)
    c.point((1, 1 / 3), label="\\text{weak}", pos="right", color="accent", hollow=True, r=2.0, size="scriptsize")
    c.point((float(P[0]), float(P[1])), label=r"L^{6/5} \to L^6", pos="above left", size="scriptsize", r=1.6)
    c.label((0.6, 0.6), "q = p", pos="above left", color="muted", size="scriptsize")
