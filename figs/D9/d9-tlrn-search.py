"""D9, Chapter 5, fig:tlrn-search. The tree of prefixes for ex:tlrn-search: f is Maj_3 with the value at (1, 1, -1)
changed to -1. A vertex at level k is a set S in {1, ..., k}, with the weight W_{S|k} = sum of hat f(S u T)^2 over
T in {k+1, ..., n}; its children are S and S u {k+1}.

The program computes the coefficients and the weights exactly and checks them against the example: level 1 has 3/4
and 1/4, level 2 has 5/8 and three times 1/8, level 3 has 9/16 at {3} and 1/16 elsewhere. The kept vertices are those
of the run with the seed (3, 6) that the text reports: {} and {1} at level 1, {} at level 2, {3} at level 3. The
program checks that these are exactly the vertices with a weight of at least theta^2/2 = 0.18 among the children of
the kept vertices, and that the run made 8 estimates.
"""

from fractions import Fraction
from itertools import product
from math import prod

from mhb.figlib import figure, style

N = 3
PTS = list(product([1, -1], repeat=N))


def f(x):
    if x == (1, 1, -1):
        return -1
    return 1 if sum(x) > 0 else -1


def subsets(base):
    base = list(base)
    return [frozenset(c for c, b in zip(base, bits) if b) for bits in product([0, 1], repeat=len(base))]


HAT = {S: Fraction(sum(f(x) * prod(x[i - 1] for i in S) for x in PTS), 2**N) for S in subsets(range(1, N + 1))}
assert HAT[frozenset({3})] == Fraction(3, 4) and sum(v * v for v in HAT.values()) == 1


def weight(S, k):
    return sum(HAT[S | T] ** 2 for T in subsets(range(k + 1, N + 1)))


assert weight(frozenset(), 0) == 1
assert [weight(S, 1) for S in (frozenset(), frozenset({1}))] == [Fraction(3, 4), Fraction(1, 4)]
assert weight(frozenset(), 2) == Fraction(5, 8)
assert all(weight(S, 2) == Fraction(1, 8) for S in subsets((1, 2)) if S)
assert all(weight(S, 3) == (Fraction(9, 16) if S == {3} else Fraction(1, 16)) for S in subsets((1, 2, 3)))

THR = Fraction(36, 100) / 2
KEPT = {(1, frozenset()), (1, frozenset({1})), (2, frozenset()), (3, frozenset({3}))}
LEVELS = [[frozenset()]]
for k in range(1, N + 1):
    LEVELS.append([S | e for S in LEVELS[-1] for e in (frozenset(), frozenset({k}))])
EST = set()
alive = [frozenset()]
for k in range(1, N + 1):
    kids = [S | e for S in alive for e in (frozenset(), frozenset({k}))]
    EST |= {(k, S) for S in kids}
    alive = [S for S in kids if (k, S) in KEPT]
    assert alive == [S for S in kids if weight(S, k) >= THR]
assert len(EST) == 8 and alive == [frozenset({3})]

W, H = 0.62, 0.95


def pos(k, j):
    span = 2 ** (N - k)
    return ((j + 0.5) * span * W - 2**N * W / 2, -k * H)


def setname(S):
    return r"\emptyset" if not S else r"\{" + ", ".join(str(i) for i in sorted(S)) + r"\}"


def frac(q):
    return "1" if q == 1 else rf"\tfrac{{{q.numerator}}}{{{q.denominator}}}"


ALT = ("A binary tree with four levels: one root, then 2, 4 and 8 vertices. Each vertex shows a set and its weight. "
       "The root is the empty set with weight 1. Level 1 has the empty set with 3/4 and {1} with 1/4. Level 2 has "
       "the empty set with 5/8 and {1}, {2} and {1, 2} with 1/8 each. Level 3 has {3} with 9/16 and the other seven "
       "sets with 1/16. Shaded boxes surround the root, both vertices of level 1, the empty set of level 2 and the "
       "set {3} of level 3. The six vertices of level 3 below {1}, {2} and {1, 2} are gray.")


@figure("d9-tlrn-search", size=(4.25, 2.7), alt=ALT)
def search(c):
    for k in range(1, N + 1):
        for j, S in enumerate(LEVELS[k]):
            col = "ink" if (k, S) in EST else "muted"
            (x0, y0), (x1, y1) = pos(k - 1, j // 2), pos(k, j)
            c.segment((x0 + (x1 - x0) * 0.33 / H, y0 - 0.33), (x1 - (x1 - x0) * 0.25 / H, y1 + 0.25), color=col,
                      width=style.CTRL)
    for k in range(N + 1):
        for j, S in enumerate(LEVELS[k]):
            x, y = pos(k, j)
            seen = k == 0 or (k, S) in EST
            if k == 0 or (k, S) in KEPT:
                c.rounded_rect(x - 0.29, y - 0.31, x + 0.29, y + 0.23, 0.06, color="accent", width=style.CTRL,
                               fill="accent!15")
            col = "ink" if seen else "muted"
            c.label((x, y + 0.04), setname(S), pos="center", size="footnotesize", color=col)
            c.label((x, y - 0.16), frac(weight(S, k)), pos="center", size="footnotesize", color=col)
    for k in range(N + 1):
        c.text((-2**N * W / 2 - 0.15, -k * H), f"level {k}", pos="left", size="footnotesize")
