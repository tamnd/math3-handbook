"""G13, Chapter 12, fig:fop-grassmannian. The six charts of Gr(2, 4) with the number of their common points over F_2."""

from itertools import combinations, product
from math import cos, pi, sin

from mhb.figlib import FULL, figure

ORDER = [(1, 2), (1, 3), (2, 3), (3, 4), (2, 4), (1, 4)]      # around the hexagon; opposite sets are disjoint
R, r = 2.0, 0.42


def planes():
    """The planes in F_2^4 as sets of three nonzero vectors."""
    vs = [v for v in product((0, 1), repeat=4) if any(v)]
    return {frozenset((a, b, tuple((x + y) % 2 for x, y in zip(a, b, strict=True)))) for a, b in combinations(vs, 2)}


def in_chart(plane, chart):
    """The projection to the two coordinates is injective."""
    i, j = chart
    return all(v[i - 1] or v[j - 1] for v in plane)


ALL = planes()
CHART = {i: {w for w in ALL if in_chart(w, i)} for i in ORDER}
assert len(ALL) == 35 and all(len(s) == 16 for s in CHART.values()) and set().union(*CHART.values()) == ALL
PAIRS = {(i, j): len(CHART[i] & CHART[j]) for i, j in combinations(ORDER, 2)}
assert all(n == (6 if not set(i) & set(j) else 8) for (i, j), n in PAIRS.items())
assert sum(n == 6 for n in PAIRS.values()) == 3
ALT = ("Six circles on a hexagon with the index sets 12, 13, 23, 34, 24 and 14. Twelve solid lines join the pairs of sets "
       "with one common number. Three dashed lines through the middle join the opposite circles 12 and 34, 13 and 24, "
       "23 and 14. A legend says that a solid line means 8 common points and a dashed line 6.")


def place(k):
    a = pi / 2 - k * pi / 3 + pi / 6
    return 1.35 * R * cos(a), R * sin(a)


@figure("g13-fop-grassmannian", size=(FULL, 2.5), alt=ALT)
def grassmannian(c):
    at = {i: place(k) for k, i in enumerate(ORDER)}
    for (i, j), n in PAIRS.items():
        c.segment(at[i], at[j], color="ink" if n == 8 else "accent", width=0.8 if n == 8 else 1.2,
                  dash="solid" if n == 8 else "dashed")
    for i, p in at.items():
        c.circle(p, r, color="ink", width=0.8, fill="white")
        c.label(p, f"{i[0]}{i[1]}", pos="center")
    for y, dash, color, n in ((0.45, "solid", "ink", 8), (-0.45, "dashed", "accent", 6)):
        c.segment((4.3, y), (5.3, y), color=color, dash=dash, width=1.0)
        c.text((5.5, y), f"{n} common points", pos="right")
