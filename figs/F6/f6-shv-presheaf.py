"""F6, Chapter 12, fig:shv-presheaf. The presheaf of open subsets on the span space.

(a) The presheaf F with F(U) the set of the open sets W ⊆ U, and the restriction W ↦ W ∩ V for V ⊆ U. The arrows point
from F(U) to F(V), against the inclusions, and the sets have 1, 2, 2, 4 and 5 elements. (b) The restriction
F(X) → F({a, b}) sends the 5 open sets ∅, {a}, {b}, {a, b}, X to ∅, {a}, {b}, {a, b}, {a, b}.
"""

from mhb.figlib import FULL, figure

from _f6 import Diagram

A, B, C = 1, 2, 4
X = A | B | C
OPENS = [0, A, B, A | B, X]
F = {u: [w for w in OPENS if w & ~u == 0] for u in OPENS}


def res(u, v, w):
    """The restriction F(U) → F(V) for V ⊆ U."""
    return w & v


assert [len(F[u]) for u in OPENS] == [1, 2, 2, 4, 5]
for u in OPENS:
    for v in OPENS:
        if v & ~u == 0:
            assert all(res(u, v, w) in F[v] for w in F[u])
            for t in OPENS:                                    # functoriality: restricting in two steps or in one
                if t & ~v == 0:
                    assert all(res(v, t, res(u, v, w)) == res(u, t, w) for w in F[u])
    assert all(res(u, u, w) == w for w in F[u])
assert [res(X, A | B, w) for w in F[X]] == [0, A, B, A | B, A | B]

NAME = {0: r"\varnothing", A: r"\{a\}", B: r"\{b\}", A | B: r"\{a, b\}", X: r"X"}
ALT = ("Left: the five sets F of U, with F of X at the top, F of a b below it, F of a and F of b below that and F of "
       "the empty set at the bottom, joined by arrows that point downwards, each with its number of elements. "
       "Right: five dots for the open sets on the left and four dots on the right, with arrows; the dots X and a b "
       "on the left both go to a b.")


@figure("f6-shv-presheaf", size=(FULL, 2.0), panels=2, alt=ALT)
def presheaf(a, b):
    d = Diagram(a)
    place = {X: (0.0, 2.1), A | B: (0.0, 1.4), A: (-1.0, 0.7), B: (1.0, 0.7), 0: (0.0, 0.0)}
    for u, p in place.items():
        d.obj(str(u), p, r"F(" + NAME[u] + ")")
        a.label((p[0] + 0.55 + 0.1 * (u == A | B), p[1]), str(len(F[u])), pos="right", color="series1",
                size="scriptsize")
    for s, t in [(X, A | B), (A | B, A), (A | B, B), (A, 0), (B, 0)]:
        d.arr(str(s), str(t), color="ink")
    a.caption = r"the sets $F(U)$ and the restrictions"
    e = Diagram(b, size="scriptsize")
    for i, w in enumerate(F[X]):
        e.obj("s" + str(w), (0.0, 2.0 - 0.5 * i), "", dot=True)
        b.label((-0.12, 2.0 - 0.5 * i), NAME[w], pos="left", size="scriptsize")
    for i, w in enumerate(F[A | B]):
        e.obj("t" + str(w), (1.6, 2.0 - 0.5 * i), "", dot=True)
        b.label((1.72, 2.0 - 0.5 * i), NAME[w], pos="right", size="scriptsize")
    for w in F[X]:
        e.arr("s" + str(w), "t" + str(res(X, A | B, w)), color="series2" if w == X else "series1")
    b.caption = r"$F(X) \to F(\{a, b\})$"
