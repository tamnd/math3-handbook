"""F6, Chapter 1, fig:cat-z-to-q. Why the inclusion of Z in Q is an epimorphism of rings.

Left: two ring homomorphisms f and g from Q to a ring R that agree after the inclusion i of Z. Right: the rational
number 3/4 on the line, with the integers 3 and 4 that fix its image: f(3/4) = f(3) f(4)^{-1}, and the same for g,
so f and g agree at 3/4. The program checks the formula f(m/n) = f(m) f(n)^{-1} for the ring homomorphisms from Q
to Q × Q given by q ↦ (q, q), on the fractions with small numerator and denominator.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

from _f6 import Diagram


def diag(q):
    """The ring homomorphism Q -> Q x Q, q -> (q, q)."""
    return (q, q)


def inv(p):
    return (1 / p[0], 1 / p[1])


def mul(p, r):
    return (p[0] * r[0], p[1] * r[1])


for m in range(-6, 7):
    for n in range(1, 7):
        assert diag(Q(m, n)) == mul(diag(Q(m)), inv(diag(Q(n))))
# Z -> Q is not onto, so it is an epimorphism that is not surjective, and it is injective but has no inverse.
assert Q(3, 4) not in {Q(k) for k in range(-10, 11)}

ALT = ("Left: Z with an arrow i to Q, and two arrows f and g from Q to R. Right: a number line with the integers "
       "0 to 4 marked as dots and the point three quarters marked between 0 and 1, with the formula f of three "
       "quarters equals f of 3 times f of 4 inverse.")


@figure("f6-cat-z-to-q", size=(FULL, 1.0), panels=2, ratios=(1, 1.4), share=False, alt=ALT)
def z_to_q(a, b):
    d = Diagram(a)
    d.obj("Z", (0.0, 0.0), r"\mathbb{Z}")
    d.obj("Q", (1.3, 0.0), r"\mathbb{Q}")
    d.obj("R", (2.6, 0.0), "R")
    d.arr("Z", "Q", "i", color="accent")
    d.arr("Q", "R", "f", bend=0.2)
    d.arr("Q", "R", "g", bend=-0.2, side="right")
    a.caption = r"$f \circ i = g \circ i$"
    b.path([(-0.4, 0.0), (4.6, 0.0)], color="muted", width=0.6)
    for k in range(5):
        b.point((k, 0.0), str(k), pos="below", color="ink")
    b.point((0.75, 0.0), r"\tfrac{3}{4}", pos="above", color="accent")
    b.label((3.0, 0.55), r"f(\tfrac34) = f(3)\, f(4)^{-1}", pos="center", color="accent")
    b.caption = "the value at a fraction"
