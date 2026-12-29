"""F10, Chapter 8, fig:lawt-lattice. The eight subtoposes of the presheaves on the chain 0 < 1 < 2.

Each node is a small copy of the chain, with 0 at the bottom, and the filled dots form the subset X; the node stands
for the subtopos of the topology J_X, which is the presheaves on X. A line goes up from X to each Y with one point
more. The word under a node says whether the subtopos is open, closed, both or neither. The program finds the eight
operators by the search of Section 8.3, matches each with exactly one J_X, checks that X is a part of Y exactly when
the operator of J_Y lies below the operator of J_X, and checks the open and the closed ones: the operator of a down-set
U is u => -, which is the operator of J_U, and u v - is the operator of J_(P minus U). The subsets {1} and {0, 2} are
neither.
"""

from itertools import combinations

from mhb.figlib import figure

from _lawt import implies_op, op_of_set, or_op, poset_operators, same

P = (0, 1, 2)


def leq(a, b):
    return a <= b


SUBSETS = [frozenset(s) for k in range(4) for s in combinations(P, k)]
OPS = poset_operators(P, leq)
assert len(OPS) == 8
JX = {X: op_of_set(P, leq, X) for X in SUBSETS}
for j in OPS:
    assert sum(same(P, j, JX[X]) for X in SUBSETS) == 1


def below(j, k):
    return all(j[p][S] <= k[p][S] for p in P for S in j[p])


for X in SUBSETS:
    for Y in SUBSETS:
        assert (X <= Y) == below(JX[Y], JX[X])

DOWN = [X for X in SUBSETS if all(y in X for x in X for y in P if leq(y, x))]
assert len(DOWN) == 4
for D in DOWN:
    assert same(P, implies_op(P, leq, D), JX[D])
    assert same(P, or_op(P, leq, D), JX[frozenset(P) - D])
OPEN = set(DOWN)
CLOSED = {frozenset(P) - D for D in DOWN}
NEITHER = [X for X in SUBSETS if X not in OPEN and X not in CLOSED]
assert sorted(map(sorted, NEITHER)) == [[0, 2], [1]]


def word(X):
    if X in OPEN and X in CLOSED:
        return "open, closed"
    if X in OPEN:
        return "open"
    if X in CLOSED:
        return "closed"
    return "neither"


ALT = ("Eight small vertical copies of the chain with three dots, placed at the corners of a cube seen from the front, "
       "with lines for inclusion. The top copy has all three dots filled, the bottom copy none. Under each copy a "
       "word says open, closed, both or neither; the copies with only the middle dot filled and with the bottom "
       "and top dots filled say neither.")

SX, SY = 2.1, 1.4


def node_pos(X):
    k = len(X)
    if k in (0, 3):
        return (0.0, SY * k)
    return (sum(p - 1 for p in X) * SX, SY * k)


def mini(c, at, X):
    pts = {p: (at[0], at[1] - 0.2 + 0.2 * p) for p in P}
    c.segment(pts[0], pts[2], color="muted", width=0.5)
    for p in P:
        if p in X:
            c.point(pts[p], color="accent", r=2.0)
        else:
            c.point(pts[p], color="ink", hollow=True, r=2.0)


@figure("f10-lawt-lattice", size=(4.4, 3.4), alt=ALT)
def lattice(c):
    for X in SUBSETS:
        for Y in SUBSETS:
            if X < Y and len(Y) == len(X) + 1:
                p, q = node_pos(X), node_pos(Y)
                c.segment((p[0], p[1] + 0.3), (q[0], q[1] - 0.6), color="muted", width=0.4)
    for X in SUBSETS:
        at = node_pos(X)
        mini(c, at, X)
        c.text((at[0], at[1] - 0.3), word(X), pos="below", size="scriptsize",
               color="accent" if X in NEITHER else "ink")
