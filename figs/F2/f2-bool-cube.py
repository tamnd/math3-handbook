"""F2, Chapter 2, fig:bool-cube. The Boolean algebra of the subsets of {a, b, c} drawn as a cube, with the atoms marked.

The program lists the 8 subsets, draws an edge from A to A with one more element, and checks that there are 12 edges,
that the atoms (the elements with exactly one element below them) are the three singletons, and that each set is the
join of the atoms below it.
"""

from itertools import combinations

from mhb.figlib import figure

U = "abc"
SETS = [frozenset(s) for k in range(4) for s in combinations(U, k)]
EDGES = [(A, B) for A in SETS for B in SETS if A < B and len(B) == len(A) + 1]
assert len(SETS) == 8 and len(EDGES) == 12
ATOMS = [A for A in SETS if A and all(not (B < A) or not B for B in SETS)]
assert sorted("".join(A) for A in ATOMS) == ["a", "b", "c"]
for A in SETS:
    assert A == frozenset().union(*[X for X in ATOMS if X <= A])

POS = {}
for A in SETS:
    k = len(A)
    row = sorted((B for B in SETS if len(B) == k), key=lambda B: "".join(sorted(B)))
    if k in (1, 2):
        order = ["a", "b", "c"] if k == 1 else ["ab", "ac", "bc"]
        i = order.index("".join(sorted(A)))
        POS[A] = ((i - 1) * 1.5, k * 1.1)
    else:
        POS[A] = (0.0, k * 1.1)


def name(A):
    return r"\varnothing" if not A else r"\{" + ", ".join(sorted(A)) + r"\}"


def draw(c, marked, filled):
    for A, B in EDGES:
        c.segment(POS[A], POS[B], color="muted", width=0.5)
    for A in SETS:
        x, y = POS[A]
        on = A in marked
        w = 0.17 + 0.1 * len(A) if A else 0.2
        c.rounded_rect(x - w, y - 0.17, x + w, y + 0.17, 0.08, color="accent" if on else "ink", width=0.8 if on else 0.4,
                       fill="accent" if (on and filled) else "white")
        c.label((x, y), name(A), pos="center", color="white" if (on and filled) else ("accent" if on else "ink"),
                size="footnotesize")


ALT = ("The eight subsets of the set of a, b and c, drawn in four levels: the empty set at the bottom, the three "
       "singletons a, b and c, the three sets with two elements, and the whole set at the top. Twelve lines join each "
       "set to the sets with one more element. The three singletons, which are the atoms, are marked.")


@figure("f2-bool-cube", size=(2.9, 2.3), alt=ALT)
def cube(c):
    draw(c, set(ATOMS), filled=False)
