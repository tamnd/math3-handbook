"""D3, Chapter 7, fig:lcol-kernel. A directed triangle has no kernel; an orientation of a hexagon with a chord has one.

Panel (a): the arcs 0 -> 1 -> 2 -> 0. Panel (b): the directed cycle 0 -> 1 -> ... -> 5 -> 0 with the chord 0 -> 3,
and the kernel {1, 3, 5} filled. The method: the program lists all kernels of both directed graphs by search over the
sets of vertices: the triangle has none, and the second graph has exactly the two kernels {0, 2, 4} and {1, 3, 5}.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import arc, ring  # noqa: E402
from lcolkit import dot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402


def kernels(n, arcs):
    out = []
    for k in range(n + 1):
        for K in combinations(range(n), k):
            ind = not any(u in K and v in K for u, v in arcs)
            absorb = all(any(u == x and v in K for u, v in arcs) for x in range(n) if x not in K)
            if ind and absorb:
                out.append(set(K))
    return out


TRI = [(0, 1), (1, 2), (2, 0)]
HEX = [(i, (i + 1) % 6) for i in range(6)] + [(0, 3)]
assert kernels(3, TRI) == []
assert kernels(6, HEX) == [{0, 2, 4}, {1, 3, 5}]
K = {1, 3, 5}
PT = ring(3, 0.75, start=90.0)
PH = ring(6, 0.95, start=150.0)

ALT = ("Two panels. (a) Three dots with arrows around a triangle in one direction, none filled. (b) Six dots on a "
       "hexagon with arrows around it in one direction and one arrow across the middle; three dots in every other "
       "place are filled, and every hollow dot has an arrow to a filled one.")


@figure("d3-lcol-kernel", size=(WIDE, 1.8), panels=2, alt=ALT)
def kernel(a, b):
    for u, v in TRI:
        arc(a, PT[u], PT[v], gap=0.11)
    for i, p in enumerate(PT):
        dot(a, p, label=str(i), pos=90.0 + 120.0 * i, hollow=True)
    for u, v in HEX:
        arc(b, PH[u], PH[v], gap=0.11)
    for i, p in enumerate(PH):
        dot(b, p, 1 if i in K else None, str(i), pos=150.0 + 60.0 * i, hollow=i not in K)
    a.caption = "no kernel"
    b.caption = r"the kernel $\{1, 3, 5\}$"
