"""S7, Chapter 10, fig:cubv-practice-solids. Solids for the exercises, made of cubes of 1 cm. P: a layer 3 by 2 with
a row of 3 on top at the back, 9 cubes, 2 hidden. Q: a box 2 by 2 by 3, 12 cubes, 2 hidden. R: steps of 3 by 3, 2 by 2 and
1 by 1 at the back left, 14 cubes, 5 hidden. S: a column of 3 with one cube on each side at the bottom, 5 cubes.

Method: lists of unit cubes; s7_cubv.hidden() finds the cubes that show no face. The asserts check the counts and
the hidden cubes that the solutions name.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import block, cubes, hidden, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

P_ = block(3, 2, 1) + block(3, 1, 1, 0, 1, 1)
Q = block(2, 2, 3)
R = block(3, 3, 1) + block(2, 2, 1, 0, 1, 1) + block(1, 1, 1, 0, 2, 2)
S = block(1, 1, 3, 1, 0, 0) + [(0, 0, 0), (2, 0, 0)]
SOLIDS = {"P": P_, "Q": Q, "R": R, "S": S}
assert [len(s) for s in SOLIDS.values()] == [9, 12, 14, 5]
assert all(len(set(s)) == len(s) for s in SOLIDS.values())
assert sorted(hidden(P_)) == [(0, 1, 0), (1, 1, 0)] and hidden(S) == []
assert sorted(hidden(Q)) == [(0, 1, 0), (0, 1, 1)]
assert sorted(hidden(R)) == [(0, 1, 0), (0, 2, 0), (0, 2, 1), (1, 1, 0), (1, 2, 0)]
X0 = {"P": 0, "Q": 4.2, "R": 7.6, "S": 12.4}
WIDE = {"P": 3, "Q": 2, "R": 3, "S": 3}


@figure("s7-cubv-practice-solids", size=(FULL, 1.45), alt="Four solids made of cubes. P is a layer of 3 by 2 cubes with a row of 3 cubes on top at the back. Q is a box 2 cubes long, 2 wide and 3 high. R is a set of steps: a layer of 3 by 3, a layer of 2 by 2 on it at the back left, and one cube on top. S is a column of 3 cubes with one cube on each side at the bottom.")
def cubv_practice_solids(c):
    kid(c)
    for name, s in SOLIDS.items():
        cubes(c, s, o=(X0[name], 0))
        c.text((X0[name] + WIDE[name] / 2, -0.45), name, size="normalsize")
