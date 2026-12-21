"""F6, Chapter 12, fig:shv-open-sets. The span space and its category of open sets.

(a) The set X = {a, b, c} with the open sets ∅, {a}, {b}, {a, b} and X. The smallest open set that contains c is X.
(b) The category Open(X), with one arrow U → V for each inclusion U ⊆ V. The figure draws the 5 arrows that are not
composites. With the 5 identities and the 4 composites, there are 14 morphisms.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

from _f6 import Diagram, poset_morphisms

A, B, C = 1, 2, 4                                             # the points a, b, c as bits
X = A | B | C
OPENS = [0, A, B, A | B, X]
assert all((u | v) in OPENS and (u & v) in OPENS for u in OPENS for v in OPENS)
assert min((u for u in OPENS if u & C), key=lambda u: bin(u).count("1")) == X

morphisms = poset_morphisms(OPENS, lambda u, v: u & ~v == 0)
assert len(morphisms) == 14
strict = [(u, v) for u, v in morphisms if u != v]
hasse = [(u, v) for u, v in strict if not any(u != w != v and (u, w) in strict and (w, v) in strict for w in OPENS)]
assert len(strict) == 9 and len(hasse) == 5 and len(strict) - len(hasse) == 4


def count_topologies(n):
    """The number of topologies on n points, by testing each family of subsets that contains ∅ and the whole set."""
    full, middle = (1 << n) - 1, list(range(1, (1 << n) - 1))
    total = 0
    for k in range(len(middle) + 1):
        for fam in combinations(middle, k):
            T = set(fam) | {0, full}
            total += all((u | v) in T and (u & v) in T for u in T for v in T)
    return total


assert count_topologies(3) == 29

ALT = ("Left: three dots a, b and c in a row. A small rounded box encloses a, another encloses b, a larger box "
       "encloses a and b, and the largest box encloses all three. Right: the five open sets as a diagram, with the "
       "empty set at the bottom, the sets a and b above it, the set a b above them and X at the top, joined by five "
       "arrows that point upwards.")


BOXES = [(-0.25, -0.25, 0.25, 0.25, 0.2, "series1"), (0.75, -0.25, 1.25, 0.25, 0.2, "series1"),
         (-0.45, -0.45, 1.45, 0.45, 0.3, "series2"), (-0.65, -0.65, 2.4, 0.65, 0.4, "muted")]


@figure("f6-shv-open-sets", size=(FULL, 2.0), panels=2, alt=ALT)
def open_sets(a, b):
    for (x0, y0, x1, y1, r, col) in BOXES:
        a.rounded_rect(x0, y0, x1, y1, r, color=col)
    for x, name in enumerate("abc"):
        a.point((x, 0), color="ink")
        a.label((x, 0), name, pos="below", size="small")
    a.label((1.1, 0.45), r"\{a, b\}", pos="above", color="series2", size="scriptsize")
    a.label((2.15, 0.65), r"X", pos="above", color="muted", size="scriptsize")
    a.caption = r"the span space"
    d = Diagram(b)
    d.obj("0", (0.0, 0.0), r"\varnothing")
    d.obj("a", (-0.9, 0.7), r"\{a\}")
    d.obj("b", (0.9, 0.7), r"\{b\}")
    d.obj("ab", (0.0, 1.4), r"\{a, b\}")
    d.obj("X", (0.0, 2.1), r"X")
    for s, t in [("0", "a"), ("0", "b"), ("a", "ab"), ("b", "ab"), ("ab", "X")]:
        d.arr(s, t)
    b.caption = r"$\mathsf{Open}(X)$"
