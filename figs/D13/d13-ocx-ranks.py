"""D13, Chapter 7, fig:ocx-ranks. The rank-selected poset P_S of B_4 for S = {1, 3}: the four sets with one element
below the four sets with three elements. Checked: the 4 + 4 sets and the 12 pairs in which a set with one element
lies in a set with three elements; with a new bottom and top, the Moebius function of P_S from bottom to top is -5,
equal to -1 + 8 - 12; and 5 permutations of 1, 2, 3, 4 have the descent set {1, 3}, so beta(S) = 5 =
(-1)^(|S| - 1) * (-5)."""

from itertools import combinations, permutations

from mhb.figlib import figure

LOW = [frozenset((i,)) for i in (1, 2, 3, 4)]
HIGH = [frozenset((1, 2, 3, 4)) - {i} for i in (1, 2, 3, 4)]
PAIRS = [(a, b) for a in LOW for b in HIGH if a < b]
assert len(PAIRS) == 12
ELTS = ["bot"] + LOW + HIGH + ["top"]


def less(x, y):
    if x == y:
        return False
    if x == "bot" or y == "top":
        return True
    if x == "top" or y == "bot":
        return False
    return x < y


mu = {}
for y in ELTS:
    mu[y] = 1 if y == "bot" else -sum(mu[x] for x in ELTS if less(x, y))
assert mu["top"] == -5 == -1 + len(LOW) + len(HIGH) - len(PAIRS)
DES = [p for p in permutations((1, 2, 3, 4)) if {i + 1 for i in range(3) if p[i] > p[i + 1]} == {1, 3}]
assert len(DES) == 5 == (-1) ** (2 - 1) * mu["top"]
assert not any(a < b for a, b in combinations(LOW, 2))

XS = (-1.5, -0.5, 0.5, 1.5)
AT = {s: (x, 0.0) for s, x in zip(LOW, XS)}
AT.update({s: (x, 1.1) for s, x in zip(HIGH, XS)})


def name(s):
    return "".join(map(str, sorted(s)))


ALT = ("Two rows of four points. The bottom row holds the sets 1, 2, 3 and 4, the top row the sets 234, 134, 124 "
       "and 123, with the set that lacks i above the set i. Twelve segments join each set in the bottom row to the "
       "three sets in the top row that contain it.")


@figure("d13-ocx-ranks", size=(4.0, 1.45), aspect="equal", alt=ALT)
def draw(c):
    for a, b in PAIRS:
        c.segment(AT[a], AT[b], width=0.6, color="muted")
    for s in LOW + HIGH:
        c.point(AT[s], label=name(s), pos="below" if len(s) == 1 else "above", r=1.8, color="ink", lcolor="ink",
                size="scriptsize")
