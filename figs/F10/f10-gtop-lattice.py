"""F10, Chapter 2, fig:gtop-lattice. The eight topologies on the poset 0 < 2, 1 < 2, ordered by inclusion.

Each node is a small copy of the poset, with 2 above 0 and 1. The filled dots form the subset X, and the node stands
for the topology J_X in which a sieve on p covers when it contains each element of X below p. More points give fewer
covering sieves, so J_X is contained in J_Y exactly when Y is a part of X: the top node, with no filled dot, is the
topology in which every sieve covers, and the bottom node is the trivial topology. The program lists all topologies on
the poset by a search, checks that there are eight, that they are the J_X, and that the order is reversed inclusion.
"""

from itertools import chain, combinations

from mhb.figlib import figure

from _gtop import down_closure, is_sieve, pullback

P = (0, 1, 2)


def leq(a, b):
    return a == b or b == 2


SIEVES = {p: [frozenset(s) for k in range(4) for s in combinations(P, k) if is_sieve(frozenset(s), p, leq, P)]
          for p in P}
assert [len(SIEVES[p]) for p in P] == [2, 2, 5]


def is_topology(J):
    for p in P:
        if frozenset(x for x in P if leq(x, p)) not in J[p]:
            return False
        for S in J[p]:
            if any(pullback(S, q, leq) not in J[q] for q in P if leq(q, p)):
                return False
        for R in SIEVES[p]:
            if R not in J[p] and any(all(pullback(R, q, leq) in J[q] for q in S) for S in J[p]):
                return False
    return True


def subsets(xs):
    return chain.from_iterable(combinations(xs, k) for k in range(len(xs) + 1))


ALL = []
for c0 in subsets(SIEVES[0]):
    for c1 in subsets(SIEVES[1]):
        for c2 in subsets(SIEVES[2]):
            J = {0: frozenset(c0), 1: frozenset(c1), 2: frozenset(c2)}
            if is_topology(J):
                ALL.append(J)
assert len(ALL) == 8


def JX(X):
    return {p: frozenset(S for S in SIEVES[p] if all(x in S for x in X if leq(x, p))) for p in P}


TOPS = {frozenset(X): JX(X) for X in subsets(P)}
assert sorted(map(str, TOPS.values())) == sorted(map(str, ALL))


def contained(J, K):
    return all(J[p] <= K[p] for p in P)


for X, J in TOPS.items():
    for Y, K in TOPS.items():
        assert contained(J, K) == (Y <= X)
assert down_closure([0, 1], leq, P) == frozenset({0, 1})

ALT = ("Eight small copies of the poset with 2 above 0 and 1, placed at the corners of a cube seen from the front, "
       "with lines for the order. The top copy has no filled dot; the three below it have one filled dot each; the "
       "next three have two; the bottom copy has all three dots filled.")

SX, SY = 1.25, 0.95


def node_pos(X):
    k = len(X)
    if k in (0, 3):
        return (0.0, SY * (3 - k))
    return (sum(p - 1 for p in X) * SX, SY * (3 - k))


MINI = {0: (-0.17, -0.13), 1: (0.17, -0.13), 2: (0.0, 0.13)}


def mini(c, at, X):
    pts = {p: (at[0] + MINI[p][0], at[1] + MINI[p][1]) for p in P}
    for p in (0, 1):
        c.segment(pts[p], pts[2], color="muted", width=0.5)
    for p in P:
        if p in X:
            c.point(pts[p], color="accent", r=2.0)
        else:
            c.point(pts[p], color="ink", hollow=True, r=2.0)


@figure("f10-gtop-lattice", size=(4.4, 2.7), alt=ALT)
def lattice(c):
    for X in TOPS:
        for Y in TOPS:
            if Y < X and len(X) == len(Y) + 1:  # J_X lies one step below J_Y
                p, q = node_pos(X), node_pos(Y)
                c.segment((p[0], p[1] + 0.25), (q[0], q[1] - 0.25), color="muted", width=0.4)
    for X in TOPS:
        mini(c, node_pos(X), X)
    c.text((0.4, 3 * SY), "every sieve covers", pos="right", size="footnotesize")
    c.text((0.4, 0.0), "the trivial topology", pos="right", size="footnotesize")
