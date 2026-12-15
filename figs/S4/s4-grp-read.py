"""S4, Chapter 2, fig:s4-grp-read. The number 245 368 107 read group by group: a brace under each group, with the
group read as a number of 1 to 999 and the name of the group: 245 million, 368 thousand, 107.

Method: groups() cuts the digits; the name of a group is million, thousand or nothing; the code checks that
245 x 1 000 000 + 368 x 1000 + 107 is the number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import groups  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 245368107
G = groups(N)
NAMES = ["million", "thousand", ""]
assert sum(int(g) * 1000 ** (len(G) - 1 - i) for i, g in enumerate(G)) == N
STEP, GAP = 0.7, 1.1


@figure("s4-grp-read", size=(WIDE, 1.35), alt="The number 245 368 107 with a brace under each group of three digits. The braces say 245 million, 368 thousand and 107.")
def read(c):
    kid(c)
    x = 0.0
    for g, name in zip(G, NAMES):
        gx = x
        for d in g:
            c.label((x + STEP / 2, 0.0), d, pos="center", size="Huge")
            x += STEP
        word = f"\\text{{{int(g)} {name}}}" if name else str(int(g))
        c.brace((x - 0.05, -0.55), (gx + 0.05, -0.55), word, size="large", color="accent")
        x += GAP
    c.path([(-0.2, -1.35), (x - GAP + 0.2, 0.5)], color=None)
