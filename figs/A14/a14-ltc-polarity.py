"""A14, Chapter 1, fig:ltc-polarity. Left: the six nonempty proper subsets of {1, 2, 3} ordered by inclusion. Right:
its Dedekind-MacNeille completion. Checked: {1} and {2} have no common lower bound, so the ordered set is not a
lattice; the cuts (the sets A with A = (A^u)^l) are computed from the polarity of the order, there are 8, and they are
the six principal down-sets with the empty set and the whole set."""

from itertools import combinations

from mhb.figlib import figure

P = [frozenset(s) for k in (1, 2) for s in combinations((1, 2, 3), k)]
assert len(P) == 6


def le(x, y):
    return x <= y


assert not [z for z in P if le(z, frozenset({1})) and le(z, frozenset({2}))]


def upper(a):
    return frozenset(y for y in P if all(le(x, y) for x in a))


def lower(b):
    return frozenset(x for x in P if all(le(x, y) for y in b))


ALL = [frozenset(s) for k in range(7) for s in combinations(P, k)]
CUTS = {a for a in ALL if lower(upper(a)) == a}
DOWN = {p: frozenset(x for x in P if le(x, p)) for p in P}
assert len(CUTS) == 8 and CUTS == set(DOWN.values()) | {frozenset(), frozenset(P)}


def name(s):
    return r"\{" + ", ".join(str(x) for x in sorted(s)) + r"\}"


AT = {frozenset({1}): (-1.1, 0), frozenset({2}): (0, 0), frozenset({3}): (1.1, 0),
      frozenset({1, 2}): (-1.1, 1.2), frozenset({1, 3}): (0, 1.2), frozenset({2, 3}): (1.1, 1.2)}
COVERS = [(x, y) for x in P for y in P if x < y]
assert len(COVERS) == 6
BOT, TOP = (0, -1.2), (0, 2.4)

ALT = ("Two Hasse diagrams. On the left, the sets {1}, {2}, {3} in a row, and above them {1, 2}, {1, 3}, {2, 3}; "
       "each set with one point is joined to the two sets with two points that contain it, so the lines form a "
       "zigzag. On the right, the same six sets in the same places, with a new least element, the empty cut, "
       "below them and a new largest element P above them, both in color and joined to the three sets of the "
       "nearest row.")


@figure("a14-ltc-polarity", size=(4.2, 1.9), panels=2, alt=ALT)
def polarity(c1, c2):
    for c in (c1, c2):
        for x, y in COVERS:
            c.segment(AT[x], AT[y], color="ink", width=0.6)
    for s, p in AT.items():
        c1.point(p, label=name(s), pos="below" if len(s) == 1 else "above", r=2.0, size="scriptsize", halo=True)
        # In the right panel the accent lines go up and down from each point, so the labels go to the side.
        side = "left" if p[0] < 0 else "right" if p[0] > 0 else 40 if len(s) == 2 else -20
        c2.point(p, label=name(s), pos=side, r=2.0, size="scriptsize", halo=True)
    for s in P:
        if len(s) == 1:
            c2.segment(BOT, AT[s], color="accent", width=0.6)
        else:
            c2.segment(AT[s], TOP, color="accent", width=0.6)
    c2.point(BOT, label=r"\varnothing", pos="right", r=2.2, color="accent", lcolor="ink", size="scriptsize",
             halo=True)
    c2.point(TOP, label="P", pos="right", r=2.2, color="accent", lcolor="ink", size="scriptsize", halo=True)
    c1.view(-1.6, 1.6, -1.45, 2.65)
