"""D2, Chapter 9, fig:mob-boolean. The Boolean lattice of the subsets of {1, 2, 3, 4}, with one interval coloured.

The method: the program lists the 16 subsets by size, in rows of 1, 4, 6, 4, 1, and joins each set to the sets with
one more element. It checks that the interval [{1}, {1, 2, 3}] holds the four sets {1}, {1, 2}, {1, 3}, {1, 2, 3},
with the four covers of a square, as a copy of B_2.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

ROWS = [[frozenset(s) for s in combinations(range(1, 5), k)] for k in range(5)]
assert [len(r) for r in ROWS] == [1, 4, 6, 4, 1]
LO, HI = frozenset({1}), frozenset({1, 2, 3})
INTERVAL = [s for r in ROWS for s in r if LO <= s <= HI]
assert sorted(map(sorted, INTERVAL)) == [[1], [1, 2], [1, 2, 3], [1, 3]]
EDGES = [(s, t) for k in range(4) for s in ROWS[k] for t in ROWS[k + 1] if s < t]
assert len(EDGES) == 32
assert sum(1 for s, t in EDGES if s in INTERVAL and t in INTERVAL) == 4

ALT = ("The 16 subsets of 1, 2, 3, 4 in five rows: the empty set at the bottom, then the four single elements, the "
       "six pairs, the four triples and the whole set at the top. Lines join each set to the sets with one more "
       "element. The sets 1, 12, 13 and 123 and the four lines between them are coloured, a small square inside "
       "the diagram.")


def name(s):
    return "".join(map(str, sorted(s))) if s else r"$\varnothing$"


@figure("d2-mob-boolean", size=(FULL * 0.75, 2.7), alt=ALT)
def boolean(c):
    where = {}
    for k, row in enumerate(ROWS):
        for i, s in enumerate(row):
            where[s] = ((i - (len(row) - 1) / 2) * 0.85, 0.85 * k)
    for s, t in EDGES:
        hot = s in INTERVAL and t in INTERVAL
        c.segment(where[s], where[t], color="series1" if hot else "light",
                  width=style.CURVE * 1.4 if hot else style.CTRL)
    for s, p in where.items():
        hot = s in INTERVAL
        c.circle(p, 0.2, color="series1" if hot else "muted", width=style.VECTOR,
                 fill="series1!20" if hot else "white")
        c.label(p, name(s), pos="center", size="scriptsize", math=False)
