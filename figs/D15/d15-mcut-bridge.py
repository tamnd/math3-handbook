"""D15, Chapter 1, fig:mcut-bridge. Two copies of K_4 joined by one edge, the bridge.

The program checks by a search over all 127 cuts that the bridge is the only minimum cut, with 1 edge, and that
every other cut has at least 3 edges. It computes the exact law of the contraction algorithm by a table over the
partitions that a run can reach, and checks that the run returns the bridge with probability 6571/15015, about 0.4376,
against the bound 2/(8 * 7) = 1/28 of the theorem of Karger.
"""

from fractions import Fraction
from itertools import combinations

from mhb.figlib import figure, style

N = 8
EDGES = [e for off in (0, 4) for e in combinations(range(off, off + 4), 2)] + [(3, 4)]
assert len(EDGES) == 13


def size(side):
    return sum(1 for a, b in EDGES if (a in side) != (b in side))


CUTS = [frozenset(s) for k in range(1, N) for s in combinations(range(1, N), k)]
assert len(CUTS) == 127
BRIDGE = frozenset(range(4, 8))
assert size(BRIDGE) == 1 and all(size(s) >= 3 for s in CUTS if s != BRIDGE)


def law():
    level = {tuple(range(N)): Fraction(1)}
    for _ in range(N - 2):
        nxt = {}
        for lab, p in level.items():
            live = [(a, b) for a, b in EDGES if lab[a] != lab[b]]
            for a, b in live:
                x, y = lab[a], lab[b]
                new = tuple(x if t == y else t for t in lab)
                nxt[new] = nxt.get(new, 0) + p / len(live)
        level = nxt
    out = {}
    for lab, p in level.items():
        side = frozenset(v for v in range(N) if lab[v] != lab[0])
        out[side] = out.get(side, 0) + p
    return out


P = law()[BRIDGE]
assert P == Fraction(6571, 15015) and abs(float(P) - 0.4376) < 5e-5 and P > 12 * Fraction(1, 28)

ALT = ("Two copies of K 4 side by side. Each is drawn as a triangle with a fourth vertex inside, joined to all "
       "three corners. The right corner of the left triangle and the left corner of the right triangle are joined "
       "by one thick colored edge, marked bridge.")

POS = {0: (0.0, 1.0), 1: (0.0, 0.0), 2: (0.36, 0.5), 3: (1.0, 0.5),
       4: (2.0, 0.5), 5: (3.0, 1.0), 6: (3.0, 0.0), 7: (2.64, 0.5)}


@figure("d15-mcut-bridge", size=(3.2, 1.3), aspect="equal", alt=ALT)
def draw(c):
    for a, b in EDGES[:-1]:
        c.segment(POS[a], POS[b], width=style.VECTOR)
    c.segment(POS[3], POS[4], color="series2", width=style.CURVE)
    c.text((1.5, 0.5), "bridge", pos="above", size="footnotesize", color="series2")
    for v, p in POS.items():
        c.point(p, r=2.4)
