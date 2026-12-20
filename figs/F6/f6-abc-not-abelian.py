"""F6, Chapter 9, fig:abc-not-abelian. Multiplication by 2 on Z is a monomorphism and an epimorphism in the category of free abelian groups of finite rank, but it is not an isomorphism.

(a) The map 2: Z → Z has kernel 0. Its cokernel in Ab is Z/2, which is not free, and its cokernel among the free
groups is 0. (b) If g, h: Z → Z^n satisfy g ∘ 2 = h ∘ 2, then 2(g(1) - h(1)) = 0 in Z^n, so g = h. The program checks
the tests for mono and epi on all maps between Z and Z^2 with entries from -3 to 3. It checks that each such map q
with q ∘ 2 = 0 is 0, and that 2k is even for each integer k, so that 2k = 1 has no solution.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

R = range(-3, 4)
vecs = list(product(R, repeat=2))                # a map Z → Z^2 is the image of 1
for g, h in product(vecs, repeat=2):              # epi: g ∘ 2 = h ∘ 2 implies g = h
    if all(2 * a == 2 * b for a, b in zip(g, h)):
        assert g == h
rows = vecs                                       # a map Z^2 → Z is a row (a, b)
for u, v in product(rows, repeat=2):              # mono: 2 ∘ u = 2 ∘ v implies u = v
    if all(2 * a == 2 * b for a, b in zip(u, v)):
        assert u == v
assert [q for q in vecs if all(2 * a == 0 for a in q)] == [(0, 0)]     # the cokernel among free groups is 0
assert sorted({x % 2 for x in range(-10, 11)}) == [0, 1]                  # Z / 2Z has 2 classes
assert (1 + 1) % 2 == 0                                                    # the class of 1 has order 2, not free
assert all((2 * k) % 2 == 0 for k in range(-100, 101))                     # 2k is even, never 1

ALT = ("Left: an arrow 2 from Z to Z, and from the second Z an arrow up to Z/2 marked Ab and an arrow down to 0 "
       "marked free, for the cokernel in each category. Right: an arrow 2 from Z to Z followed by two parallel arrows g and h "
       "from Z to Z^n, with the implication from g of 2 equal to h of 2 to g equal to h below.")


@figure("f6-abc-not-abelian", size=(FULL, 1.8), panels=2, alt=ALT)
def not_abelian(a, b):
    d = Diagram(a, size="small", label_size="scriptsize")
    d.obj("Z1", (0.0, 0.5), r"\mathbb{Z}")
    d.obj("Z2", (1.5, 0.5), r"\mathbb{Z}")
    d.obj("Q", (3.2, 1.1), r"\mathbb{Z}/2")
    d.obj("O", (3.2, -0.1), "0")
    d.arr("Z1", "Z2", "2")
    d.arr("Z2", "Q", r"\mathsf{Ab}", color="muted", offset=0.04)
    d.arr("Z2", "O", r"\text{free}", side="right", color="accent", offset=0.06)
    a.caption = "two cokernels of $2$"
    e = Diagram(b, size="small", label_size="scriptsize")
    e.obj("Z1", (0.0, 0.5), r"\mathbb{Z}")
    e.obj("Z2", (1.5, 0.5), r"\mathbb{Z}")
    e.obj("F", (3.0, 0.5), r"\mathbb{Z}^n")
    e.arr("Z1", "Z2", "2")
    e.arr("Z2", "F", "g", shift=0.09)
    e.arr("Z2", "F", "h", shift=-0.09, side="right")
    b.label((1.5, -0.3), r"2g(1) = 2h(1) \implies g(1) = h(1)", size="scriptsize", pos="center")
    b.caption = "$2$ is an epimorphism among free groups"
