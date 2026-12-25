"""C6, Chapter 10, fig:cpsr-blocks. The entries of a vector in falling order, cut into blocks of 4.

The program checks that each entry of a block is at most the mean of the block before it, and the two bounds of
eq:cpsr-blocks for this vector.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

H = [3.0, 2.6, 2.2, 2.1, 1.7, 1.5, 1.4, 1.1, 0.9, 0.85, 0.6, 0.55, 0.45, 0.3, 0.2, 0.15]
K = 4
BLOCKS = [H[i:i + K] for i in range(0, len(H), K)]
assert H == sorted(H, reverse=True)
for one, two in zip(BLOCKS, BLOCKS[1:]):
    assert max(two) <= sum(one) / K
    assert math.hypot(*two) <= sum(one) / math.sqrt(K)
assert sum(math.hypot(*b) for b in BLOCKS[1:]) <= sum(H) / math.sqrt(K)

ALT = ("Sixteen bars of falling height in four groups of four, with the names S_0 to S_3 under the groups. Over each "
       "group after the first one a dashed line shows the mean of the group before it, and no bar of the group reaches "
       "above the line.")


@figure("c6-cpsr-blocks", size=(FULL * 0.85, 1.7), aspect="auto", alt=ALT)
def blocks(a):
    a.axes(0, 17.2, 0, 3.3, xlabel="", ylabel="", xticks=(), yticks=[1, 2, 3], over=0.1)
    for b, block in enumerate(BLOCKS):
        x = 0.4 + b * 4.2
        for i, v in enumerate(block):
            a.path([(x + i, 0), (x + i + 0.8, 0), (x + i + 0.8, v), (x + i, v)], closed=True, color="ink", width=0.5,
                   fill=tint("ink", 0.45 if b == 0 else 0.8))
        if b:
            mean = sum(BLOCKS[b - 1]) / K
            a.segment((x - 0.1, mean), (x + 3.9, mean), color="accent", width=1.0, dash="dashed")
        a.label((x + 1.9, -0.32), f"S_{b}", pos="center", size="scriptsize")
