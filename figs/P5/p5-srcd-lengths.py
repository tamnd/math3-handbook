"""P5, Chapter 5, fig:srcd-lengths. The Shannon code and Huffman's code for ten letters.

The program runs Huffman's algorithm and checks the means 3.65 and 3.05, and that Huffman's length is below log(1/p)
for seven letters.
"""

import heapq
import math

from mhb.figlib import FULL, figure, tint

P = [0.24, 0.18, 0.14, 0.11, 0.09, 0.08, 0.06, 0.05, 0.03, 0.02]
N = len(P)
LOG = [math.log2(1 / p) for p in P]
SHANNON = [math.ceil(v) for v in LOG]
heap = [(p, i, [i]) for i, p in enumerate(P)]
HUFFMAN = [0] * N
heapq.heapify(heap)
while len(heap) > 1:
    (p, _, s), (q, k, t) = heapq.heappop(heap), heapq.heappop(heap)
    for i in s + t:
        HUFFMAN[i] += 1
    heapq.heappush(heap, (p + q, N + k, s + t))
assert SHANNON == [3, 3, 3, 4, 4, 4, 5, 5, 6, 6] and HUFFMAN == [2, 3, 3, 3, 3, 4, 4, 4, 5, 5]
assert abs(sum(p * v for p, v in zip(P, SHANNON)) - 3.65) < 1e-9
assert abs(sum(p * v for p, v in zip(P, HUFFMAN)) - 3.05) < 1e-9
assert sum(h < v for h, v in zip(HUFFMAN, LOG)) == 7

ALT = ("A graph with ten letters on the horizontal axis, with their chances 0.24 down to 0.02, and the length from 0 to 6 "
       "on the vertical axis. The bars of the Shannon code have the heights 3, 3, 3, 4, 4, 4, 5, 5, 6, 6. The points of "
       "Huffman's code have the heights 2, 3, 3, 3, 3, 4, 4, 4, 5, 5. A line for log(1/p(x)) rises from 2.06 to 5.64 and "
       "stays below the tops of the bars.")


@figure("p5-srcd-lengths", size=(FULL, 2.7), aspect="auto", alt=ALT)
def lengths(c):
    c.axes(0, 10.6, 0, 6, xlabel="p(x)", ylabel="", xticks=list(range(1, N + 1)), xticklabels=[f"{p:g}" for p in P],
           yticks=[1, 2, 3, 4, 5, 6], zero="", over=0.3)
    for i, v in enumerate(SHANNON, 1):
        c.polygon([(i - 0.3, 0), (i + 0.3, 0), (i + 0.3, v), (i - 0.3, v)], color="muted", width=0.6,
                  fill=tint("accent", 0.85))
    c.curve([(i, v) for i, v in enumerate(LOG, 1)], color="ink", width=1.0)
    for i, v in enumerate(HUFFMAN, 1):
        c.point((i, v), color="accent", r=2.4)
    c.polygon([(0.9, 5.75), (1.4, 5.75), (1.4, 6.05), (0.9, 6.05)], color="muted", width=0.6, fill=tint("accent", 0.85))
    c.text((1.5, 5.9), "Shannon code", pos="right", size="footnotesize")
    c.point((1.15, 5.3), color="accent", r=2.4)
    c.text((1.5, 5.3), "Huffman's code", pos="right", size="footnotesize")
    c.segment((0.9, 4.7), (1.4, 4.7), color="ink", width=1.0)
    c.label((1.5, 4.7), r"\log (1/p(x))", pos="right", size="footnotesize")
