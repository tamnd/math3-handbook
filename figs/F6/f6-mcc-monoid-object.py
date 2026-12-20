"""F6, Chapter 10, fig:mcc-monoid-object. The associativity diagram of a monoid object, and the ring Z/6 as a monoid object in (Ab, ⊗, Z).

(a) For a monoid object M with the multiplication μ : M ⊗ M → M, written M M for M ⊗ M, the two paths from (M M) M to M
are equal. The unit η : I → M satisfies two more equations, with the unitors. (b) The multiplication table of Z/6. The
map (a, b) ↦ a b is bilinear, so it is a homomorphism μ : Z/6 ⊗ Z/6 → Z/6, and the unit is η(1) = 1. The program checks
bilinearity, associativity and the unit laws on all elements. It also checks that Z/6 ⊗ Z/6 has six elements, by the
formula Z/m ⊗ Z/n ≅ Z/gcd(m, n), and that the generator 1 ⊗ 1 has order 6.
"""

from itertools import product
from math import gcd

from mhb.figlib import FULL, figure

from _f6 import Diagram

N = 6
R = range(N)


def mu(a, b):
    return a * b % N


for a, b, c in product(R, repeat=3):
    assert mu((a + b) % N, c) == (mu(a, c) + mu(b, c)) % N          # bilinear in the first place
    assert mu(a, (b + c) % N) == (mu(a, b) + mu(a, c)) % N          # and in the second
    assert mu(mu(a, b), c) == mu(a, mu(b, c))                       # the associativity diagram
for a in R:
    assert mu(1, a) == a == mu(a, 1)                                # the unit diagrams, with η(1) = 1
assert gcd(N, N) == 6
# 1 ⊗ 1 has order 6: the bilinear map (a, b) ↦ a b mod 6 sends k (1 ⊗ 1) to k, which is 0 only for k ≡ 0
assert [k for k in range(1, 7) if mu(k % N, 1) == 0] == [6]

ALT = ("Left: a pentagon of arrows from (MM)M to M. The top path is alpha to M(MM), then 1 tensor mu to MM, then mu down "
       "to M. The bottom path is mu tensor 1 to MM, then mu to M. Right: the six by six multiplication table of Z/6, with "
       "the rows and the columns 0 to 5. The entry in row a and column b is a b mod 6, and the row and the column of 1 "
       "repeat the headers.")


@figure("f6-mcc-monoid-object", size=(FULL, 1.9), panels=2, alt=ALT)
def monoid_object(a, b):
    d = Diagram(a, size="small", label_size="scriptsize")
    d.obj("L", (0.0, 1.3), "(MM)M")
    d.obj("C", (1.8, 1.3), "M(MM)")
    d.obj("R", (3.6, 1.3), "MM")
    d.obj("D", (0.0, 0.0), "MM")
    d.obj("M", (3.6, 0.0), "M")
    d.arr("L", "C", r"\alpha")
    d.arr("C", "R", r"1 \otimes \mu")
    d.arr("R", "M", r"\mu")
    d.arr("L", "D", r"\mu \otimes 1", side="right")
    d.arr("D", "M", r"\mu", side="right")
    a.caption = "associativity"
    step = 0.3
    b.label((0.0, 1.8), r"\cdot", size="scriptsize", pos="center", color="muted")
    for k in R:
        b.label((step * (k + 1), 1.8), str(k), size="scriptsize", pos="center", color="muted")
        b.label((0.0, 1.8 - step * (k + 1)), str(k), size="scriptsize", pos="center", color="muted")
    for i, j in product(R, repeat=2):
        col = "accent" if 1 in (i, j) else "ink"
        b.label((step * (j + 1), 1.8 - step * (i + 1)), str(mu(i, j)), size="scriptsize", pos="center", color=col)
    b.segment((0.15, 1.95), (0.15, -0.15), color="muted")
    b.segment((-0.15, 1.65), (step * 6 + 0.15, 1.65), color="muted")
    b.caption = r"the ring $\mathbb{Z}/6$"
