"""F1, Chapter 6, fig:hasse-subsets. The Hasse diagram of the subsets of {1, 2, 3}, ordered by inclusion.

The subsets stand in four levels by their number of elements, and a line joins S below T when T is S with one more
element. A chain from the empty set to {1, 2, 3} is in the accent. The method: the program computes the covers from
the inclusion order and checks that each cover adds exactly one element.
"""

import itertools

from mhb.figlib import figure, style

U = (1, 2, 3)
SUBS = [frozenset(s) for k in range(4) for s in itertools.combinations(U, k)]
COVERS = [(s, t) for s in SUBS for t in SUBS if s < t and not any(s < m < t for m in SUBS)]
assert len(COVERS) == 12 and all(len(t - s) == 1 for s, t in COVERS)
CHAIN = [frozenset(), frozenset({1}), frozenset({1, 2}), frozenset({1, 2, 3})]


def name(s):
    return "\\varnothing" if not s else "\\{" + ",".join(str(i) for i in sorted(s)) + "\\}"


def place(s):
    level = [t for t in SUBS if len(t) == len(s)]
    k = level.index(s)
    return (1.25 * (k - (len(level) - 1) / 2), 0.85 * len(s))


ALT = ("Eight subsets in four levels: the empty set at the bottom; {1}, {2}, {3} above it; {1, 2}, {1, 3}, {2, 3} "
       "above those; {1, 2, 3} at the top. A line joins two subsets when the upper one has one more element. The path "
       "from the empty set through {1} and {1, 2} to {1, 2, 3} is in colour.")


@figure("f1-hasse-subsets", size=(3.0, 2.6), alt=ALT)
def hasse(c):
    on = {(CHAIN[k], CHAIN[k + 1]) for k in range(3)}
    for s, t in COVERS:
        hot = (s, t) in on
        c.segment(place(s), place(t), color="accent" if hot else "ink", width=style.CURVE if hot else style.VECTOR)
    for s in SUBS:
        x = place(s)[0]
        pos = "below" if len(s) == 0 else "above" if len(s) == 3 else "left" if x < 0 else "right" if x > 0 else (
            -30 if len(s) == 1 else 150)
        c.point(place(s), name(s), pos=pos, color="accent" if s in CHAIN else "ink")
