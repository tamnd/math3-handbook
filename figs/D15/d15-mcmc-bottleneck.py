"""D15, Chapter 9, fig:mcmc-bottleneck. The independent sets of K_{3,3} and the steps between them.

The program lists the subsets of the six vertices, L = {1, 2, 3} and R = {4, 5, 6}, and keeps the independent sets
of K_{3,3}. It checks that there are 15 of them (ex:mcmc-k33): the empty set, 7 nonempty subsets of L and 7 of R.
It joins two sets when one adds or removes one vertex, as one step of Glauber dynamics does, and checks that the
only lines from a set inside L to a set inside R pass through the empty set, and that the empty set has exactly 6
lines, to the 6 sets of size 1.
"""

import itertools

from mhb.figlib import FULL, figure, style

L, R = (1, 2, 3), (4, 5, 6)
ALL = [frozenset(s) for k in range(7) for s in itertools.combinations(L + R, k)]
IND = [s for s in ALL if not (s & set(L) and s & set(R))]
assert len(IND) == 15
EDGES = [(s, t) for s in IND for t in IND if s < t and len(t - s) == 1]
EMPTY = frozenset()
assert sum(1 for s, t in EDGES if s == EMPTY) == 6
for s, t in EDGES:
    if s != EMPTY:
        assert (s | t) <= set(L) or (s | t) <= set(R)


def place(s):
    """The place of a set: the sets inside L to the left, by size, and the sets inside R to the right."""
    if not s:
        return (0.0, 0.0)
    left = s <= set(L)
    side = L if left else R
    k = len(s)
    row = {1: list(itertools.combinations(side, 1)), 2: list(itertools.combinations(side, 2)),
           3: [side]}[k]
    i = row.index(tuple(sorted(s)))
    y = 0.0 if k == 3 else (1 - i) * 1.0
    return (-k if left else k, y)


def name(s):
    return r"\{" + ", ".join(str(v) for v in sorted(s)) + r"\}" if s else r"\emptyset"


ALT = ("A graph with 15 points. The empty set is in the middle. To its left are the subsets of L = {1, 2, 3}: three "
       "sets of size 1 in a column, three sets of size 2 in a column further left, and {1, 2, 3} at the far left. "
       "The right side shows the subsets of R = {4, 5, 6} in the same way. Lines join two sets that differ by one "
       "vertex. The empty set has lines only to the six sets of size 1, so every path from the left half to the "
       "right half passes through it. Words under the two halves read nonempty subsets of L and nonempty "
       "subsets of R.")


@figure("d15-mcmc-bottleneck", size=(0.85 * FULL, 2.4), aspect="auto", alt=ALT)
def draw(c):
    for s, t in EDGES:
        hot = s == EMPTY
        c.segment(place(s), place(t), color="series1" if hot else "muted",
                  width=style.CURVE if hot else style.CTRL)
    for s in IND:
        p = place(s)
        c.point(p, r=2.6 if not s else 2.0, color="series1" if not s else "ink")
        c.label(p, name(s), pos="above" if s else "below", size="footnotesize", gap=4.0, halo=True)
    c.text((-2.0, -1.65), "nonempty subsets of L", size="footnotesize")
    c.text((2.0, -1.65), "nonempty subsets of R", size="footnotesize")
