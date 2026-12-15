"""D3, Chapter 7, fig:lcol-k33. Why the lists of fig:lcol-opening admit no coloring.

Both sides carry the lists {1,2}, {1,3}, {2,3}. Panel (a) colors the top side 1, 1, 2, so the top uses the set
A = {1,2}, and the bottom vertex with the list {1,2} has no color left. Panel (b) colors the top side 2, 3, 3, with
A = {2,3}, and the bottom vertex with the list {2,3} is stuck. The method: for each of the 8 colorings of the top
side, the program checks that the top uses at least two colors and that some bottom list lies inside them; it draws
two of these colorings and gives the other bottom vertices a free color.
"""

import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402
from lcolkit import dot, lst  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LISTS = [(1, 2), (1, 3), (2, 3)]
POS_T = [(1.1 * i, 1.0) for i in range(3)]
POS_B = [(1.1 * i, 0.0) for i in range(3)]
for top in product(*LISTS):
    A = set(top)
    assert len(A) >= 2 and any(set(s) <= A for s in LISTS)


def bottom(top):
    A = set(top)
    return [next((x for x in s if x not in A), None) for s in LISTS]


CASES = [(1, 1, 2), (2, 3, 3)]
for top in CASES:
    assert all(top[i] in LISTS[i] for i in range(3)) and bottom(top).count(None) == 1

ALT = ("Two panels, each with the six dots of the complete bipartite graph and the lists {1,2}, {1,3}, {2,3} in each "
       "row; the chosen color of a dot is printed in bold. (a) The top dots get 1, 1, 2; the bottom dot with the list "
       "{1,2} is hollow, since both its colors are used above. (b) The top dots get 2, 3, 3; the bottom dot with the "
       "list {2,3} is hollow.")


@figure("d3-lcol-k33", size=(WIDE, 1.45), panels=2, alt=ALT)
def k33(a, b):
    for c, top in ((a, CASES[0]), (b, CASES[1])):
        for p in POS_T:
            for q in POS_B:
                edge(c, p, q, color="muted")
        for i, p in enumerate(POS_T):
            dot(c, p, top[i], lst(LISTS[i], top[i]), pos="above")
        for i, (p, x) in enumerate(zip(POS_B, bottom(top))):
            dot(c, p, x, lst(LISTS[i], x), pos="below", hollow=x is None)
    a.caption = r"the top uses $\{1, 2\}$"
    b.caption = r"the top uses $\{2, 3\}$"
