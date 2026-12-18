"""F6, Chapter 3, fig:eqv-preorder. A preorder and its poset of classes.

The preorder on {-2, -1, 0, 1, 2} has x ≤ y when |x| ≤ |y|. Its classes of isomorphic elements are {0}, {-1, 1} and
{-2, 2}. The program checks that the relation is reflexive and transitive, computes the classes as the sets of x
with x ≤ y and y ≤ x, checks that [x] ≤ [y] does not depend on the representatives, and checks that the order on the
classes is the chain 0 < 1 < 2.
"""

from itertools import product

from mhb.figlib import figure

from _f6 import Diagram, poset_morphisms

P = [-2, -1, 0, 1, 2]


def leq(x, y):
    return abs(x) <= abs(y)


assert all(leq(x, x) for x in P)
assert all(leq(x, z) for x, y, z in product(P, repeat=3) if leq(x, y) and leq(y, z))
classes = sorted({frozenset(y for y in P if leq(x, y) and leq(y, x)) for x in P}, key=lambda c: min(map(abs, c)))
assert classes == [frozenset({0}), frozenset({-1, 1}), frozenset({-2, 2})]
cls = {x: i for i, c in enumerate(classes) for x in c}
for x, y in product(P, repeat=2):
    assert all(leq(x2, y2) == leq(x, y) for x2 in classes[cls[x]] for y2 in classes[cls[y]])
quotient = {(cls[x], cls[y]) for x, y in poset_morphisms(P, leq)}
assert quotient == {(i, j) for i in range(3) for j in range(3) if i <= j}

ALT = ("On the left, the numbers 0, then -1 and 1, then -2 and 2, in three rows, with arrows both ways inside a row "
       "and arrows up from row to row. On the right, the chain 0, 1, 2 with arrows up.")


@figure("f6-eqv-preorder", size=(3.6, 1.9), panels=2, ratios=(1.4, 1), alt=ALT)
def preorder(a, b):
    d = Diagram(a)
    place = {0: (1.0, 0.0), -1: (0.4, 1.0), 1: (1.6, 1.0), -2: (0.4, 2.0), 2: (1.6, 2.0)}
    for x, p in place.items():
        d.obj(str(x), p, str(x))
    for u, v in ((-1, 1), (-2, 2)):
        d.arr(str(u), str(v), "", bend=0.15, color="accent")
        d.arr(str(v), str(u), "", bend=0.15, color="accent")
    for u, v in ((0, -1), (0, 1), (-1, -2), (1, 2)):
        d.arr(str(u), str(v), "")
    a.caption = r"$x \le y$ when $|x| \le |y|$"
    e = Diagram(b)
    for i in range(3):
        e.obj(f"c{i}", (0.0, float(i)), str(i))
    e.arr("c0", "c1", "")
    e.arr("c1", "c2", "")
    b.caption = "the classes"
