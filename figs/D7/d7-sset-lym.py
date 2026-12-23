"""D7, Chapter 6, fig:sset-lym. The maximal chains through {1, 2} and through {3} in the subsets of [4].

The method: the program lists the 24 orders of the four elements, keeps the chains that pass through the given set,
and draws the steps that occur in one of them. It checks the numbers 4 and 6 and that no chain is in both lists.
"""

import os
import sys
from itertools import permutations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ssetkit import box, covers, level, places  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LEVELS = [level(4, k) for k in range(5)]
SETS = [s for r in LEVELS for s in r]
AT = places(LEVELS, dx=1.0, dy=1.25)
CHAINS = [[tuple(sorted(p[:i])) for i in range(5)] for p in permutations((1, 2, 3, 4))]
A = [c for c in CHAINS if (1, 2) in c]
B = [c for c in CHAINS if (3,) in c]
assert len(CHAINS) == 24 and len(A) == 4 and len(B) == 6 and not any(c in B for c in A)
ALT = ("Two copies of the picture of the 16 subsets of the numbers 1 to 4. Left, the four paths from the empty set to "
       "1234 through the marked set 12: they use 1 or 2 below it, and 123 or 124 above it. Right, the six paths "
       "through the marked set 3: they use one of 13, 23, 34 and then a triple with 3.")


@figure("d7-sset-lym", size=(FULL, 2.6), panels=2, alt=ALT)
def lym(a, b):
    for c, chains, mark, cap in ((a, A, (1, 2), "4 chains"), (b, B, (3,), "6 chains")):
        steps = {(x[i], x[i + 1]) for x in chains for i in range(4)}
        used = {s for x in chains for s in x}
        for s, t in covers(SETS):
            if (s, t) not in steps:
                c.segment(AT[s], AT[t], color="light", width=0.5)
        for s, t in sorted(steps):
            c.segment(AT[s], AT[t], color="accent", width=1.4)
        for s in SETS:
            box(c, AT[s], s, 0.4, 0.21, marked=s == mark, size="scriptsize" if s not in used else "footnotesize")
        c.caption = cap
