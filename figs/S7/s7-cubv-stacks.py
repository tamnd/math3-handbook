"""S7, Chapter 10, fig:cubv-stacks. Four solids made of cubes, A to D, for counting with hidden cubes.
A: a 2 by 2 by 2 cube, 8 cubes, 1 hidden. B: a staircase of columns 1, 2 and 3 high, 6 cubes, none hidden.
C: a layer 3 by 2 with a row of 2 cubes on top at the left, 8 cubes, 1 hidden. D: a box 3 by 2 by 2, 12 cubes, 2 hidden.

Method: each solid is a list of unit cubes; s7_cubv.hidden() finds the cubes with no face in view. The asserts check
the counts and the hidden cubes that the text names.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import block, cubes, hidden, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A = block(2, 2, 2)
B = [(i, 0, k) for i in range(3) for k in range(i + 1)]
C = block(3, 2, 1) + block(1, 2, 1, 0, 0, 1)
D = block(3, 2, 2)
SOLIDS = {"A": A, "B": B, "C": C, "D": D}
assert [len(s) for s in SOLIDS.values()] == [8, 6, 8, 12]
assert all(len(set(s)) == len(s) for s in SOLIDS.values())
assert hidden(A) == [(0, 1, 0)]
assert hidden(B) == [] and hidden(C) == [(0, 1, 0)]
assert sorted(hidden(D)) == [(0, 1, 0), (1, 1, 0)]
X0 = {"A": 0, "B": 3.6, "C": 7.9, "D": 12.2}
WIDE = {"A": 2, "B": 3, "C": 3, "D": 3}


@figure("s7-cubv-stacks", size=(FULL, 1.35), alt="Four solids made of cubes. A is a big cube 2 cubes long, 2 wide and 2 high. B is a staircase with columns of 1, 2 and 3 cubes. C is a layer of 3 by 2 cubes with a row of 2 cubes on top at the left end. D is a box 3 cubes long, 2 wide and 2 high.")
def cubv_stacks(c):
    kid(c)
    for name, s in SOLIDS.items():
        cubes(c, s, o=(X0[name], 0))
        c.text((X0[name] + WIDE[name] / 2, -0.45), name, size="normalsize")
