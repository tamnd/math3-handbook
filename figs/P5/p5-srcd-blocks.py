"""P5, Chapter 5, fig:srcd-blocks. The least cost for each flip, for codes of blocks.

The mean length of a best code is the sum of the chances of all joins of Huffman's algorithm. The program runs it on
all blocks of n flips, with whole numbers, and checks the values of the text.
"""

import heapq
import math

from mhb.figlib import FULL, figure


def cost(n):
    """The least mean number of bits for each flip, for blocks of n flips with the chance 1/10."""
    heap = [9 ** (n - k) for k in range(n + 1) for _ in range(math.comb(n, k))]
    heapq.heapify(heap)
    total = 0
    while len(heap) > 1:
        s = heapq.heappop(heap) + heapq.heappop(heap)
        total += s
        heapq.heappush(heap, s)
    return total / 10 ** n / n


COST = [cost(n) for n in range(1, 11)]
H = -0.1 * math.log2(0.1) - 0.9 * math.log2(0.9)
assert [round(v, 3) for v in COST[:4]] == [1, 0.645, 0.533, 0.493] and round(COST[7], 3) == 0.476
assert round(COST[5], 3) == 0.470 and round(COST[6], 3) == 0.474
assert all(H <= v < H + 1 / n for n, v in enumerate(COST, 1)) and abs(H - 0.469) < 1e-4

ALT = ("A graph with the block size n from 1 to 10 on the horizontal axis and the bits for each flip from 0.4 to 1 on the "
       "vertical one. The points are 1, 0.645, 0.533, 0.493, 0.480, 0.470, 0.474, 0.476, 0.475 and 0.477. A dashed "
       "line at 0.469 lies below all of them, and just below them from n = 5 on. A thin curve falls from 1 near n = 2 to 0.569 at n = 10 and lies above all "
       "points from n = 2 on.")


@figure("p5-srcd-blocks", size=(0.9 * FULL, 2.5), aspect="auto", alt=ALT)
def blocks(c):
    c.axes(0, 10.4, 0.4, 1, xlabel="n", ylabel="", xticks=list(range(1, 11)), yticks=[0.469, 0.6, 0.8, 1],
           origin=(0, 0.4), zero="", over=0.03)
    c.segment((0, H), (10.4, H), color="muted", width=0.8, dash="dashed")
    lo = 1 / (1 - H)
    c.curve([(lo + (10.4 - lo) * i / 100, H + 1 / (lo + (10.4 - lo) * i / 100)) for i in range(101)], color="ink",
            width=0.7)
    for n, v in enumerate(COST, 1):
        c.point((n, v), color="accent", r=2.2)
    c.label((4, H + 0.25), r"0.469 + \frac{1}{n}", pos="above right", size="footnotesize")
