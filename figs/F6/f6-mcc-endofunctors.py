"""F6, Chapter 10, fig:mcc-endofunctors. A monad is a monoid object in the endofunctors with composition, shown for the monad T = M × - of a monoid M.

(a) The associativity of μ : T T → T as a monoid object, where T T is the composite T ∘ T. The morphism μ ⊗ 1_T is the
horizontal composite μ T, and 1_T ⊗ μ is T μ. (b) The monad T = M × - on Set for M = Z/3 under addition, on the set X =
{a, b}. The element (1, (2, (0, a))) of T T T(X) goes to (0, a) on both paths. The program checks both paths on all 54
elements of T T T(X), and the unit laws with η(x) = (0, x). It also runs through all 3^9 binary operations on {0, 1, 2}.
The monad laws hold for exactly 11 of them, the associative operations with 0 as their unit.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

M, X = range(3), ("a", "b")


def monad(op):
    def mu(t):                          # T T X → T X, (m, (n, x)) ↦ (m n, x)
        m, (n, x) = t
        return (op[m][n], x)

    def mu_T(t):                        # μ T: T T T X → T T X, (m, (n, t)) ↦ (m n, t)
        m, (n, s) = t
        return (op[m][n], s)

    def T_mu(t):                        # T μ: T T T X → T T X, (m, s) ↦ (m, μ(s))
        m, s = t
        return (m, mu(s))

    return mu, mu_T, T_mu


def laws(op):
    mu, mu_T, T_mu = monad(op)
    TTT = [(m, (n, (k, x))) for m, n, k, x in product(M, M, M, X)]
    assoc = all(mu(T_mu(t)) == mu(mu_T(t)) for t in TTT)
    TX = [(m, x) for m, x in product(M, X)]
    unit = all(mu((0, t)) == t == mu((t[0], (0, t[1]))) for t in TX)   # μ ∘ η T = 1 = μ ∘ T η
    return assoc and unit


add = [[(m + n) % 3 for n in M] for m in M]
mu, mu_T, T_mu = monad(add)
t = (1, (2, (0, "a")))
assert mu_T(t) == (0, (0, "a")) and T_mu(t) == (1, (2, "a"))
assert mu(mu_T(t)) == mu(T_mu(t)) == (0, "a")
assert laws(add) and len(list(product(M, M, M, X))) == 54
count = 0
for vals in product(M, repeat=9):
    op = [list(vals[3 * m:3 * m + 3]) for m in M]
    monoid = all(op[op[a][b]][c] == op[a][op[b][c]] for a, b, c in product(M, repeat=3)) and \
        all(op[0][a] == a == op[a][0] for a in M)
    assert laws(op) == monoid
    count += monoid
assert count == 11         # the monoid structures on {0, 1, 2} with 0 as the unit

ALT = ("Left: a square with TTT at the top left, TT at the top right and at the bottom left, and T at the bottom right. "
       "The arrows are T mu, equal to 1 tensor mu, along the top, mu T, equal to mu tensor 1, down the left side, and mu "
       "on the other two sides. Right: the same square with elements: (1, (2, (0, a))) at the top left, (1, (2, a)) at "
       "the top right, (0, (0, a)) at the bottom left and (0, a) at the bottom right.")


def square(c, objs, names, size):
    d = Diagram(c, size=size, label_size="scriptsize")
    d.obj("A", (0.0, 1.3), objs[0])
    d.obj("B", (3.0, 1.3), objs[1])
    d.obj("C", (0.0, 0.0), objs[2])
    d.obj("D", (3.0, 0.0), objs[3])
    d.arr("A", "B", names[0])
    d.arr("B", "D", names[1])
    d.arr("A", "C", names[2], side="right")
    d.arr("C", "D", names[1], side="right")


@figure("f6-mcc-endofunctors", size=(FULL, 1.8), panels=2, alt=ALT)
def endofunctors(a, b):
    square(a, ("TTT", "TT", "TT", "T"), (r"1_T \otimes \mu = T\mu", r"\mu", r"\mu \otimes 1_T = \mu T"), "small")
    a.caption = r"associativity of $\mu$"
    square(b, (r"(1, (2, (0, a)))", r"(1, (2, a))", r"(0, (0, a))", r"(0, a)"),
           (r"T\mu", r"\mu", r"\mu T"), "small")
    b.caption = r"$T = \mathbb{Z}/3 \times -$"
