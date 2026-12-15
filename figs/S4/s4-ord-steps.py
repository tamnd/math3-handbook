"""S4, Chapter 7, fig:s4-ord-steps. The steps of 30 - (2 + 4) x 3 one under the other: in each line the part that is
worked out next has a box, so the brackets go first, then the product, then the subtraction: 30 - 6 x 3 = 30 - 18 = 12.

Method: each line is the line before with the boxed part replaced by its value; the code computes each line with the
usual order and checks that all the lines have the same value, 12.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ord import tokens, value  # noqa: E402

from mhb.figlib import figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

LINES = [
    (["30", "-", "(", "2", "+", "4", ")", "x", "3"], (2, 6)),
    (["30", "-", "6", "x", "3"], (2, 4)),
    (["30", "-", "18"], (0, 2)),
    (["12"], None),
]
for k in range(len(LINES) - 1):
    toks, (i, j) = LINES[k]
    nxt = toks[:i] + [str(value(toks[i:j + 1]))] + toks[j + 1:]
    assert nxt == LINES[k + 1][0], (nxt, LINES[k + 1][0])
assert len({value(t) for t, _ in LINES}) == 1 and value(LINES[0][0]) == 12
NAMES = ["brackets", "multiply", "subtract", ""]


@figure("s4-ord-steps", size=(3.4, 2.3), alt="The expression 30 minus open bracket 2 plus 4 close bracket times 3, worked out in four lines. In each line the part that is worked out next has a box around it. The last line is 12.")
def steps(c):
    kid(c)
    for k, (toks, box) in enumerate(LINES):
        y = -k * 0.62
        if k:
            c.label((-0.25, y), "=", pos="center", size="large")
        tokens(c, toks, 0.0, y, box=box)
        if NAMES[k]:
            c.text((2.2, y), NAMES[k], pos="right", color="muted", size="normalsize")
