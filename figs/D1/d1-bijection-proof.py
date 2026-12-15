"""D1, Chapter 1, fig:bijection-proof. The toggle of the element 1 pairs the even and the odd subsets of {1, 2, 3}.

The left column lists the subsets of even size, the right column the subsets of odd size, and an arrow joins S to
t(S), where t adds 1 to S or takes it away. The method: the program computes t on all eight subsets, checks that it
sends each even subset to an odd one, that t(t(S)) = S, and that its values on the even column are the four odd
subsets, each once; the right column is then drawn in the order of the images.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import column, dots, link, oval  # noqa: E402

from mhb.figlib import figure  # noqa: E402

N = 3
ALL = [frozenset(c) for k in range(N + 1) for c in combinations(range(1, N + 1), k)]


def t(s):
    return s - {1} if 1 in s else s | {1}


EVEN = [s for s in ALL if len(s) % 2 == 0]
ODD = [t(s) for s in EVEN]
assert all(len(s) % 2 == 1 for s in ODD)
assert sorted(map(sorted, ODD)) == sorted(sorted(s) for s in ALL if len(s) % 2 == 1)
assert all(t(t(s)) == s for s in ALL)
assert len(EVEN) == len(ODD) == 2 ** (N - 1)

ALT = ("Two ovals side by side. The left one, even size, holds the empty set, {1, 2}, {1, 3} and {2, 3}. The right "
       "one, odd size, holds {1}, {2}, {3} and {1, 2, 3}. Arrows go from the empty set to {1}, from {1, 2} to {2}, "
       "from {1, 3} to {3} and from {2, 3} to {1, 2, 3}, each labelled toggle 1.")


def tex(s):
    return r"\varnothing" if not s else r"\{" + ", ".join(map(str, sorted(s))) + r"\}"


@figure("d1-bijection-proof", size=(3.2, 2.3), alt=ALT)
def bijection(c):
    xe, xo = 0.0, 2.2
    pe = column(xe, len(EVEN), 0.42)
    po = column(xo, len(ODD), 0.42)
    oval(c, xe - 0.2, 0.0, 0.72, 1.0, name=r"\text{even size}")
    oval(c, xo + 0.2, 0.0, 0.72, 1.0, name=r"\text{odd size}")
    dots(c, pe, [tex(s) for s in EVEN], side="left")
    dots(c, po, [tex(s) for s in ODD], side="right")
    for p, q in zip(pe, po):
        link(c, p, q, color="accent")
    c.label(((xe + xo) / 2, pe[0][1]), r"\text{toggle } 1", pos="above", size="footnotesize")
