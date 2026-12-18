"""C3, Chapter 3, fig:luc-growth-wilkinson. The growth factor of elimination on Wilkinson's matrix W_n for
n = 2, 4, ..., 60, with partial, rook and complete pivoting.

The program factors W_n with the three strategies of _luc.lu and checks that partial pivoting gives 2^(n - 1)
exactly, that it reaches 1/u = 2^53 at n = 54, and that rook and complete pivoting give 2 for every n."""

import math

from _c3 import logaxes
from _luc import growth, wilkinson
from mhb.figlib import WIDE, figure

NS = list(range(2, 61, 2))
G = {s: [growth(wilkinson(n), s) for n in NS] for s in ("partial", "rook", "complete")}
assert all(g == 2.0 ** (n - 1) for n, g in zip(NS, G["partial"]))
assert growth(wilkinson(54), "partial") == 2.0 ** 53
assert all(g == 2.0 for s in ("rook", "complete") for g in G[s])

ALT = ("A plot of the growth factor of Wilkinson's matrix against n from 2 to 60, on a scale of powers of ten. "
       "The accent dots of partial pivoting rise on a straight line, the line 2 to the power n - 1, and cross the "
       "dashed level 1/u = 2 to the power 53 at n = 54. The grey circles of rook and complete pivoting lie flat "
       "at the value 2.")


@figure("c3-luc-growth-wilkinson", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def growth_wilkinson(c):
    logaxes(c, 0, 62, 0, 18.5, xlabel="n", ylabel=r"\rho_n", xticks=[10, 20, 30, 40, 50, 60], xlog=False,
            yticks=[0, 3, 6, 9, 12, 15, 18], xticklabels=["10", "20", "30", "40", "50", "60"], over=1.2)
    c.curve([(n, (n - 1) * math.log10(2)) for n in (1, 62)], color="ink", width=0.5)
    c.label((40, 39 * math.log10(2)), "2^{n - 1}", pos="above left", size="footnotesize", gap=4)
    y = 53 * math.log10(2)
    c.curve([(0, y), (62, y)], color="ink", width=0.5, dash="dashed")
    c.label((2, y), "1/u", pos="above right", size="footnotesize")
    for n, g in zip(NS, G["partial"]):
        c.point((n, math.log10(g)), r=1.6, color="accent")
    for n in NS:
        c.point((n, math.log10(2)), r=2.2, color="muted", hollow=True)
    c.label((30, math.log10(2)), "rook, complete", pos="above", math=False, size="footnotesize", color="muted",
            gap=5)
    c.label((20, 19 * math.log10(2)), "partial", pos="below right", math=False, size="footnotesize",
            color="accent", gap=5)
