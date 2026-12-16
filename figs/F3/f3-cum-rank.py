"""F3, Chapter 10, fig:cum-rank. A set and its members at the heights of their ranks.

The set {3, {{0}}} and all the sets below it, each drawn at the height of its rank. The ranks are computed from the
Ackermann codes: rank(c) = max(rank(m) + 1) over the members m of c.
"""

from mhb.figlib import FULL, figure


def members(c):
    return [i for i in range(c.bit_length()) if c >> i & 1]


def rank(c):
    return max((rank(m) + 1 for m in members(c)), default=0)


THREE = 11                      # {0, 1, 2}
TOP = (1 << THREE) | (1 << 2)   # {3, {{0}}}
NAMES = {0: r"\emptyset", 1: r"\{\emptyset\}", 3: "2", 2: r"\{\{\emptyset\}\}", THREE: "3",
         TOP: r"\{3, \{\{\emptyset\}\}\}"}
POS = {0: (0, 0), 1: (0, 1), 3: (-1.2, 2), 2: (1.2, 2), THREE: (-0.6, 3), TOP: (0.3, 4)}
assert all(POS[c][1] == rank(c) for c in POS) and rank(TOP) == 4

ALT = ("Six sets drawn at the heights of their ranks, from 0 at the bottom to 4 at the top, with dashed level lines "
       "labelled rank 0 to rank 4. The empty set is at rank 0, the set containing it at rank 1, the number 2 and the "
       "set {{empty}} at rank 2, the number 3 at rank 3 and the set {3, {{empty}}} at rank 4, in colour. Lines join "
       "each set to its members.")


@figure("f3-cum-rank", size=(FULL * 0.75, 2.6), alt=ALT)
def rank_fig(c):
    for r in range(5):
        c.segment((-2.4, r), (2.6, r), color="light", dash="dashed", width=0.4)
        c.label((-2.4, r), rf"\text{{rank }} {r}", pos="left", size="scriptsize", color="muted")
    for x in POS:
        for m in members(x):
            c.segment(POS[x], POS[m], color="muted", width=0.5)
    for x, p in POS.items():
        col = "accent" if x == TOP else "ink"
        c.point(p, r=1.8, color=col)
        c.label(p, NAMES[x], pos="right", size="footnotesize", color=col)
