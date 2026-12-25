"""D14, Chapter 6, fig:ckts-count. The number of circuits against the number of functions for ten variables."""

import math

from mhb.figlib import WIDE, figure

N, TOP = 10, 80


def lists(s):
    """The binary logarithm of the number N(10, s) of lists of s gates."""
    return sum(4 + 2 * math.log2(N + 1 + i) for i in range(1, s + 1))


FUNCTIONS = 2 ** N
S = 2 ** N // (2 * N)
CROSS = min(s for s in range(TOP) if lists(s) > FUNCTIONS)
assert S == 51 and CROSS == 70
assert math.isclose(lists(S), 721.5, abs_tol=0.1)

ALT = ("A diagram with the number s of gates from 0 to 80 on the horizontal axis and binary logarithms from 0 to 1200 on "
       "the vertical axis. A solid colored curve, the logarithm of N(10, s), starts at 0 and is nearly a straight "
       "line. A dashed horizontal line at the height 1024 is the logarithm of the number of all functions. A dotted "
       "vertical line at s equal to 51 meets the curve at a dot with the height 722. The curve crosses the dashed "
       "line just before s equal to 70, where a second dotted vertical line stands.")


@figure("d14-ckts-count", size=(WIDE, 3.0), aspect="auto", alt=ALT)
def count(c):
    c.axes(0, TOP, 0, 1200, xlabel="s", ylabel="", xticks=[20, 40, S, CROSS], yticks=[400, 800, 1200],
           xticklabels=["20", "40", str(S), str(CROSS)], yticklabels=["400", "800", "1200"], origin=(0, 0), zero="0", over=0.25)
    c.segment((S, 0), (S, lists(S)), color="muted", width=0.8, dash="dotted")
    c.segment((CROSS, 0), (CROSS, FUNCTIONS), color="muted", width=0.8, dash="dotted")
    c.segment((0, FUNCTIONS), (TOP, FUNCTIONS), dash="dashed", color="ink")
    c.curve([(s, lists(s)) for s in range(TOP) if lists(s) <= 1200], color="accent")
    c.point((S, lists(S)), "722", pos="below right", color="accent")
    c.label((2, FUNCTIONS), r"\log 2^{2^{10}} = 1024", pos="above right")
    c.label((30, lists(30)), r"\log N(10, s)", pos="above left", color="accent")
