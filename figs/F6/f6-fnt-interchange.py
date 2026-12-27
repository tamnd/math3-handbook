"""F6, Chapter 2, fig:fnt-interchange. Two ways to compose four natural transformations.

Three functors F, G, H: C → D with α: F ⇒ G and β: G ⇒ H, and three functors I, J, K: D → E with γ: I ⇒ J and
δ: J ⇒ K. The interchange law says that composing each row first and then across gives the same as composing across
first: (δ ∘ γ) ∗ (β ∘ α) = (δ ∗ β) ∘ (γ ∗ α). The program checks the law in the case C = 1, D = E = B S_3, where a
functor 1 → B S_3 picks the one object, so a natural transformation between two of them is any element of S_3. A
functor B S_3 → B S_3 is an endomorphism of S_3, a natural transformation from φ to ψ is an element a with
ψ(g) a = a φ(g) for all g, and the horizontal composite of a: φ ⇒ ψ and c: χ ⇒ ω is ω(a) c = c χ(a). It runs over
all α and β, and over all γ and δ between five endomorphisms of S_3: three inner automorphisms, the trivial one, and
the one that sends the odd permutations to (1 2).
"""

from itertools import permutations, product

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

S3 = [Perm(p) for p in permutations((1, 2, 3))]


def inner(x):
    return lambda g: x * g * x.inv()


def nats(phi, psi):
    return [a for a in S3 if all(psi(g) * a == a * phi(g) for g in S3)]


def hcomp(a, c, chi, omega):
    """The component at the one object of c ∗ a, for a: φ ⇒ ψ in D and c: χ ⇒ ω in E."""
    assert omega(a) * c == c * chi(a)
    return omega(a) * c


def sign(g):
    return sum(1 for i in range(3) for j in range(i + 1, 3) if g[i] > g[j]) % 2


E, S = Perm.identity(3), Perm((2, 1, 3))
# three inner automorphisms, the trivial endomorphism, and g -> s for odd g
ENDS = [inner(x) for x in S3[:3]] + [lambda g: E, lambda g: S if sign(g) else E]
N = {(i, j): nats(ENDS[i], ENDS[j]) for i in range(len(ENDS)) for j in range(len(ENDS))}
checked = 0
for I, J, K in product(range(len(ENDS)), repeat=3):
    I_, J_, K_ = (ENDS[k] for k in (I, J, K))
    for al, be, ga, de in product(S3, S3, N[I, J], N[J, K]):
        left = hcomp(be * al, de * ga, I_, K_)
        right = hcomp(be, de, J_, K_) * hcomp(al, ga, I_, J_)
        assert left == right
        checked += 1
assert checked == 2412

ALT = ("Three dots C, D and E in a row. From C to D three arrows F, G and H, from top to bottom, with F and H curved "
       "and G straight, and double arrows alpha between F and G and beta between G and H. From D to E three arrows "
       "I, J and K of the same shapes, with double arrows gamma and delta between them.")


@figure("f6-fnt-interchange", size=(FULL, 1.7), alt=ALT)
def interchange(c):
    d = Diagram(c)
    for k, n in enumerate("CDE"):
        d.obj(n, (2.2 * k, 0.0), r"\mathcal{" + n + "}")
    for s, t, names, cells in (("C", "D", "FGH", (r"\alpha", r"\beta")), ("D", "E", "IJK", (r"\gamma", r"\delta"))):
        for name, bend in zip(names, (0.45, 0.0, -0.45)):
            side = "left" if bend >= 0 else "right"
            d.arr(s, t, name, bend=bend, side=side)
        x = (d.at[s][0] + d.at[t][0]) / 2
        for cell, y in zip(cells, (0.25, -0.25)):
            c.label((x, y), r"\Downarrow " + cell, color="accent", size="footnotesize", pos="center")
