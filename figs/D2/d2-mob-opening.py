"""D2, Chapter 9, fig:mob-opening. The partition lattice of {1, 2, 3, 4} with the values of its Möbius function.

The method: the program lists the 15 set partitions of {1, 2, 3, 4}, joins two of them when the upper one merges two
blocks of the lower one, and computes mu(0, sigma) by the recursion mu(0, sigma) = -(sum of mu(0, tau) over tau below
sigma). It checks the values against the product formula of thm:mob-partition-lattice: 1 at the bottom, -1 on the 6
atoms, 2 on the 4 partitions with a block of 3, 1 on the 3 partitions into two pairs, and -6 at the top.
"""

from itertools import combinations
from math import factorial

from mhb.figlib import FULL, figure, style


def partitions(s):
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


PARTS = [tuple(sorted(tuple(sorted(b)) for b in p)) for p in partitions([1, 2, 3, 4])]
assert len(PARTS) == 15


def finer(s, t):
    return all(any(set(b) <= set(c) for c in t) for b in s)


def covers(s, t):
    return finer(s, t) and len(s) == len(t) + 1


MU = {}
for p in sorted(PARTS, key=len, reverse=True):
    below = [q for q in PARTS if q != p and finer(q, p)]
    MU[p] = 1 if not below else -sum(MU[q] for q in below)
for p in PARTS:
    expect = 1
    for b in p:
        expect *= (-1) ** (len(b) - 1) * factorial(len(b) - 1)
    assert MU[p] == expect
assert sorted(MU.values()) == [-6] + [-1] * 6 + [1] * 4 + [2] * 4

COLOUR = {1: "series1", -1: "series2", 2: "series3", -6: "series4"}

ROW2 = [((1, 2, 3), (4,)), ((1, 2, 4), (3,)), ((1, 2), (3, 4)), ((1, 3, 4), (2,)), ((1, 3), (2, 4)),
        ((1, 4), (2, 3)), ((1,), (2, 3, 4))]
ROW1 = [tuple(sorted(((a, b),) + tuple((x,) for x in range(1, 5) if x not in (a, b))))
        for a, b in combinations(range(1, 5), 2)]
ROW2 = [tuple(sorted(p)) for p in ROW2]
assert sorted(ROW1 + ROW2) == sorted(p for p in PARTS if len(p) in (2, 3))

ALT = ("A Hasse diagram of the 15 partitions of the set 1, 2, 3, 4 in four rows. At the bottom the partition into "
       "singletons with the value 1. Above it the six partitions with one pair, each with the value minus 1. Above "
       "them the seven partitions into two blocks: the four with a block of three have the value 2 and the three "
       "with two pairs have the value 1. At the top the single block 1234 has the value minus 6. Each value sits "
       "in a coloured disc, one colour per value.")

DX, DY, R = 0.95, 1.15, 0.15


def name(p):
    return "|".join("".join(map(str, b)) for b in sorted(p, key=lambda b: (len(b) == 1, b)))


@figure("d2-mob-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    pos = {}
    for k, row in enumerate([[tuple((x,) for x in range(1, 5))], ROW1, ROW2, [((1, 2, 3, 4),)]]):
        for i, p in enumerate(row):
            pos[p] = ((i - (len(row) - 1) / 2) * DX, k * DY)
    for s in PARTS:
        for t in PARTS:
            if covers(s, t):
                (x0, y0), (x1, y1) = pos[s], pos[t]
                c.segment((x0, y0 + 0.2), (x1, y1 - 0.32), color="light", width=style.CTRL)
    for p, (x, y) in pos.items():
        col = COLOUR[MU[p]]
        c.label((x, y + 0.08), name(p), pos="center", size="scriptsize", math=False)
        c.circle((x, y - 0.17), R, color=col, width=style.VECTOR, fill=f"{col}!20")
        c.label((x, y - 0.17), str(MU[p]), pos="center", size="scriptsize", color=col)
