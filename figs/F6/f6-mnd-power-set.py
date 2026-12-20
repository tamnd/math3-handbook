"""F6, Chapter 8, fig:mnd-power-set. The multiplication of the power set monad on X = {a, b} is the union map from P(P(X)) to P(X).

Each of the 16 sets of subsets of X stands above its union. The fibres over ∅, {a}, {b} and X have 2, 2, 2 and 10
members. A set of subsets has union X when it contains X, which gives 8, or when it contains {a} and {b} but not X,
which gives 2 more. The program forms the union of each of the 16 sets of subsets and counts the fibres.
"""

from itertools import chain, combinations

from mhb.figlib import FULL, figure


def subsets(s):
    s = list(s)
    return [frozenset(c) for c in chain.from_iterable(combinations(s, k) for k in range(len(s) + 1))]


X = frozenset("ab")
P = subsets(sorted(X))
PP = subsets(P)
assert len(P) == 4 and len(PP) == 16


def union(F):
    return frozenset().union(*F)


fibre = {A: [F for F in PP if union(F) == A] for A in P}
assert [len(fibre[A]) for A in P] == [2, 2, 2, 10]
assert len([F for F in fibre[X] if X in F]) == 8 and len([F for F in fibre[X] if X not in F]) == 2


def name(A):
    if not A:
        return r"\varnothing"
    if A == X:
        return "X"
    return r"\{" + ",".join(sorted(A)) + r"\}"


def fam(F):
    if not F:
        return r"\varnothing"
    order = sorted(F, key=lambda A: (len(A), sorted(A)))
    return r"\{" + ",".join(name(A) for A in order) + r"\}"


ALT = ("Four boxes in a row, holding the sets of subsets of {a, b} whose union is the empty set, {a}, {b} and X. The "
       "first three boxes hold two sets of subsets each and the last box holds ten, in two columns. An arrow labelled "
       "mu goes down from each box to its union.")


@figure("f6-mnd-power-set", size=(FULL, 2.3), alt=ALT)
def power(a):
    xs = {P[0]: 0.0, P[1]: 1.0, P[2]: 2.0, P[3]: 3.9}
    for A in P:
        F = sorted(fibre[A], key=lambda F: (len(F), [sorted(B) for B in F]))
        x0 = xs[A]
        if len(F) == 2:
            rows = [(x0, 1.9 - 0.3 * i) for i in range(2)]
            box = (x0 - 0.45, 1.25, x0 + 0.45, 2.1)
        else:
            rows = [(x0 - 0.62 + 1.24 * (i // 5), 1.9 - 0.3 * (i % 5)) for i in range(10)]
            box = (x0 - 1.32, 0.55, x0 + 1.32, 2.1)
        a.rounded_rect(*box, 0.08, color="muted")
        for p, G in zip(rows, F):
            a.label(p, fam(G), pos="center", size="scriptsize")
        a.arrow((x0, box[1] - 0.05), (x0, 0.22), color="ink")
        a.label((x0 + 0.04, (box[1] + 0.22) / 2), r"\mu", pos="right", size="footnotesize")
        a.label((x0, 0.05), name(A), pos="center", size="footnotesize", color="accent")
