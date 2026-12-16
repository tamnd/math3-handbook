"""D12, Chapter 5, fig:dsu-rank-blocks. The ranks 0 to 65536 cut into the blocks of log*.

The rank r >= 1 lies in the block log* r, and the rank 0 in the block 0. The program computes log* r for each r up to
65536 and checks that the block j >= 1 is the interval from t(j-1)+1 to t(j), with t(0) = 1 and t(j) = 2^t(j-1). It
checks the bound of the text on the nodes of a block, the sum of n/2^r over the block below n/t(j), with exact
fractions. On the drawing the block j >= 2 ends at log2 log2 t(j), so the widths of the blocks 2, 3 and 4 follow
log2 log2 of the rank, and the blocks 0 and 1 get one unit each.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style, tint


def log_star(x):
    i = 0
    while x > 1:
        x = math.log2(x)
        i += 1
    return i


T = [1, 2, 4, 16, 65536]
assert all(T[j] == 2 ** T[j - 1] for j in range(1, 5))
BLOCK = [0] + [log_star(r) for r in range(1, 65537)]
for j in range(1, 5):
    assert [r for r in range(65537) if BLOCK[r] == j] == list(range(T[j - 1] + 1, T[j] + 1))
    assert sum(Fraction(1, 2 ** r) for r in range(T[j - 1] + 1, min(T[j], 200) + 1)) < Fraction(1, T[j])
assert [r for r in range(65537) if BLOCK[r] == 0] == [0, 1]


def at(r):
    return {0: -2.0, 1: -1.0}.get(r, math.log2(math.log2(r)) if r >= 2 else 0)


EDGE = [-2.0, -1.0, 0.0, 1.0, 2.0, 4.0]
assert [at(r) for r in (0, 1, 2, 4, 16, 65536)] == EDGE
RANGE = ["0, 1", "2", "3, 4", "5 to 16", "17 to 65536"]
NODES = ["n", "n/2", "n/4", "n/16", "n/65536"]
H = 0.45
ALT = ("A horizontal bar cut into five blocks, numbered 0 to 4. Block 0 holds the ranks 0 and 1, block 1 the "
       "rank 2, block 2 the ranks 3 and 4, block 3 the ranks 5 to 16, and block 4 the ranks 17 to 65536. Two rows "
       "under the bar give for each block the bound on its nodes, n, n/2, n/4, n/16 and n/65536, and the bound on "
       "the charges to each node, 1, 2, 4, 16 and 65536.")


@figure("d12-dsu-rank-blocks", size=(FULL, 1.3), alt=ALT, aspect="auto")
def blocks(c):
    for j in range(5):
        a, b = EDGE[j], EDGE[j + 1]
        c.polygon([(a, 0), (b, 0), (b, H), (a, H)], fill=tint("accent", 0.55 if j % 2 else 0.8), color="ink",
                  width=style.CTRL)
        c.text(((a + b) / 2, H), f"block {j}", pos="above", size="footnotesize")
        c.label(((a + b) / 2, -0.4), r"\le " + NODES[j], pos="center", size="footnotesize")
        c.label(((a + b) / 2, -0.8), r"\le " + str(T[j]), pos="center", size="footnotesize")
        c.text(((a + b) / 2, H / 2), RANGE[j], size="footnotesize")
    c.text((-2.1, -0.4), "nodes", pos="left", size="footnotesize")
    c.text((-2.1, -0.8), "charges per node", pos="left", size="footnotesize")
    c.text((-2.1, H / 2), "ranks", pos="left", size="footnotesize")
