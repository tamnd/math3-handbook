"""D13, Chapter 7, fig:ocx-hexagon. Left: the Boolean lattice B_3. Right: its proper part as a complex, a hexagon.
Checked: the 8 subsets of {1, 2, 3} and their 12 covers; the 6 proper subsets with the 6 pairs in which one contains
the other, which form one cycle; reduced Euler characteristic -1 + 6 - 6 = -1, equal to mu(empty set, {1, 2, 3})
computed by the recursion of the Moebius function."""

import math
from itertools import combinations

from mhb.figlib import figure

SETS = [frozenset(c) for k in range(4) for c in combinations((1, 2, 3), k)]
COVERS = [(a, b) for a in SETS for b in SETS if a < b and len(b) == len(a) + 1]
assert len(SETS) == 8 and len(COVERS) == 12

PROPER = [s for s in SETS if 0 < len(s) < 3]
PAIRS = [(a, b) for a in PROPER for b in PROPER if a < b]
assert len(PROPER) == 6 and len(PAIRS) == 6
assert all(sum(1 for p in PAIRS if s in p) == 2 for s in PROPER)

mu = {}
for s in sorted(SETS, key=len):
    mu[s] = 1 if not s else -sum(mu[t] for t in SETS if t < s)
assert mu[frozenset((1, 2, 3))] == -1 == -1 + len(PROPER) - len(PAIRS)


def name(s):
    return r"\varnothing" if not s else "".join(map(str, sorted(s)))


LEFT = {}
for s in SETS:
    row = [name(t) for t in SETS if len(t) == len(s)]
    LEFT[s] = (0.95 * (row.index(name(s)) - (len(row) - 1) / 2), 1.0 * len(s))

CYCLE = ["1", "12", "2", "23", "3", "13"]
BY = {name(s): s for s in PROPER}
for i in range(6):
    a, b = BY[CYCLE[i]], BY[CYCLE[(i + 1) % 6]]
    assert a < b or b < a
CX, CY, R = 3.7, 1.5, 1.15
ANG = {CYCLE[i]: 90 + 60 * i for i in range(6)}
RIGHT = {BY[n]: (CX + R * math.cos(math.radians(a)), CY + R * math.sin(math.radians(a))) for n, a in ANG.items()}

ALT = ("Two pictures. Left: the eight subsets of the set 1, 2, 3 in four rows, from the empty set at the bottom to "
       "the whole set at the top, with a line for each of the 12 covers. Right: the six subsets other than the empty "
       "set and the whole set, at the corners of a hexagon in the order 1, 12, 2, 23, 3, 13. Each side of the hexagon "
       "joins a set with one element to a set with two elements that contains it.")


@figure("d13-ocx-hexagon", size=(3.7, 2.0), aspect="equal", alt=ALT)
def draw(c):
    for a, b in COVERS:
        c.segment(LEFT[a], LEFT[b], width=0.4, color="muted")
    for s, (x, y) in LEFT.items():
        if len(s) in (0, 3):
            pos = "below" if not s else "above"
        else:
            pos = "left" if x < -0.01 else "right"
        c.point((x, y), label=name(s), pos=pos, r=1.8, color="ink", lcolor="ink", size="scriptsize")
    for a, b in PAIRS:
        c.segment(RIGHT[a], RIGHT[b], width=0.8, color="accent")
    for n, a in ANG.items():
        c.point(RIGHT[BY[n]], label=n, pos=a, r=1.8, color="ink", lcolor="ink", size="scriptsize")
