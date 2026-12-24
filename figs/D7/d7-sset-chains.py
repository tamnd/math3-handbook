"""D7, Chapter 6, fig:sset-chains. The six symmetric chains of the subsets of [4].

The method: the chains come from the induction in the text, starting with the empty set, and the program checks that
they contain each subset once. The order inside each level is chosen such that the chains do not cross.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ssetkit import box, covers, places  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def chains(n):
    out = [[()]]
    for x in range(1, n + 1):
        new = []
        for c in out:
            new.append(c + [c[-1] + (x,)])
            if len(c) > 1:
                new.append([s + (x,) for s in c[:-1]])
        out = new
    return out


ORDER = [[()], [(1,), (4,), (3,), (2,)], [(1, 2), (1, 4), (1, 3), (2, 3), (2, 4), (3, 4)],
         [(1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4)], [(1, 2, 3, 4)]]
SETS = [s for r in ORDER for s in r]
CHAINS = chains(4)
assert sorted(s for c in CHAINS for s in c) == sorted(SETS) and len(CHAINS) == 6
assert sorted(len(c) for c in CHAINS) == [1, 1, 3, 3, 3, 5]
# the levels are aligned on the left, so that the chains are columns
AT = {s: (i * 1.25, k * 1.0) for k, r in enumerate(ORDER) for i, s in enumerate(r)}
ALT = ("The 16 subsets of the numbers 1 to 4 in five rows, aligned on the left. Four thick vertical lines and two "
       "single sets are the six chains: empty set, 1, 12, 123, 1234; then 4, 14, 124; then 3, 13, 134; then 2, 23, "
       "234; and the single sets 24 and 34. Thin lines show the other inclusions.")


@figure("d7-sset-chains", size=(FULL, 2.7), alt=ALT)
def six(c):
    steps = {(x[i], x[i + 1]) for x in CHAINS for i in range(len(x) - 1)}
    for s, t in covers(SETS):
        if (s, t) not in steps:
            c.segment(AT[s], AT[t], color="light", width=0.5)
    for s, t in sorted(steps):
        c.segment(AT[s], AT[t], color="accent", width=2.4)
    for s in SETS:
        box(c, AT[s], s, 0.32, 0.17, marked=len(s) == 2)
