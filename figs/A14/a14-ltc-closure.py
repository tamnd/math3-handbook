"""A14, Chapter 1, fig:ltc-closure. Left: the subsets of {1, 2, 3}, with the closed sets of the closure system
{empty set, {1}, {2}, {3}, X} marked and an arrow from each set with two points to its closure. Right: the five closed
sets. Checked: the family is a closure system (it contains X and is closed under intersections), the closure of
each set with two points is X, and the join of {1} and {2} among the closed sets is X."""

from itertools import combinations

from mhb.figlib import figure

X = frozenset({1, 2, 3})
SUBSETS = [frozenset(s) for k in range(4) for s in combinations(sorted(X), k)]
CLOSED = [frozenset(), frozenset({1}), frozenset({2}), frozenset({3}), X]
assert X in CLOSED and all(a & b in CLOSED for a in CLOSED for b in CLOSED)


def closure(s):
    """The intersection of the closed sets that contain s."""
    out = X
    for c in CLOSED:
        if s <= c:
            out &= c
    return out


TWO = [s for s in SUBSETS if len(s) == 2]
assert all(closure(s) == X for s in TWO)
assert all(closure(s) == s for s in CLOSED)
JOIN12 = closure(frozenset({1}) | frozenset({2}))
assert JOIN12 == X


def name(s):
    if not s:
        return r"\varnothing"
    if s == X:
        return "X"
    return r"\{" + ", ".join(str(x) for x in sorted(s)) + r"\}"


def covers(sets):
    return [(a, b) for a in sets for b in sets if a < b and not any(a < c < b for c in sets)]


ORDER = {0: [frozenset()], 1: [frozenset({1}), frozenset({2}), frozenset({3})],
         2: [frozenset({1, 2}), frozenset({1, 3}), frozenset({2, 3})], 3: [X]}
CUBE = {s: ((i - (len(row) - 1) / 2) * 1.1, k) for k, row in ORDER.items() for i, s in enumerate(row)}
assert len(CUBE) == 8
RIGHT = {frozenset(): (0, 0), frozenset({1}): (-1.0, 1.2), frozenset({2}): (0, 1.2), frozenset({3}): (1.0, 1.2),
         X: (0, 2.4)}

ALT = ("Two Hasse diagrams. On the left, the eight subsets of 1, 2, 3 form a cube: the empty set at the bottom, the "
       "three sets with one point, the three sets with two points, and X at the top. The empty set, the three sets "
       "with one point and X are in color. The lines from the three sets with two points up to X are arrows in "
       "color. On the right, the five closed sets: the empty set at the bottom, the three sets with one point in "
       "the middle, and X at the top.")


@figure("a14-ltc-closure", size=(4.4, 2.0), panels=2, ratios=(1.2, 1.0), alt=ALT)
def closure_figure(c1, c2):
    for a, b in covers(SUBSETS):
        if a in TWO:
            c1.arrow(CUBE[a], CUBE[b], color="accent", width=0.8)
        else:
            c1.segment(CUBE[a], CUBE[b], color="ink", width=0.5)
    for s, p in CUBE.items():
        # A label at x = 0 goes between the lines at the point: up and to the right, or down and to the right.
        side = "left" if p[0] < 0 else "right" if p[0] > 0 else 30 if len(s) == 2 else -30 if len(s) == 1 else "right"
        c1.point(p, label=name(s), pos=side, r=2.0, size="scriptsize",
                 color="accent" if s in CLOSED else "ink", lcolor="ink", halo=True)
    for a, b in covers(CLOSED):
        c2.segment(RIGHT[a], RIGHT[b], color="ink", width=0.6)
    for s, p in RIGHT.items():
        c2.point(p, label=name(s), pos="left" if p[0] < 0 else "right", r=2.0, size="scriptsize",
                 color="accent", lcolor="ink", halo=True)
