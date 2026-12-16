"""A4, Chapter 3, fig:idom-universal. The universal property of the field of fractions, as a triangle.

Left: a domain R, its field of fractions Frac R with the map a -> a/1, a field K with an injective homomorphism φ, and
the unique homomorphism Φ(a/b) = φ(a)φ(b)^(-1) that closes the triangle. Right: the same triangle for Z[i] inside C,
where Φ sends the fraction (a + bi)/(c + di) to the complex number with that value. The program checks one value of Φ
with Python's complex numbers.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

a, b = complex(1, 2), complex(3, -1)
q = a / b
assert abs(q - complex(Fraction(1, 10), Fraction(7, 10))) < 1e-12

ALT = ("Two triangles of arrows. Left: R at the lower left, Frac R at the top, and K at the lower right. An arrow "
       "goes from R up to Frac R, marked a to a/1, and an arrow from R across to K, marked φ. A dashed arrow from "
       "Frac R down to K is marked Φ. Right: the same triangle with Z[i], Q(i) and C, and the dashed arrow marked "
       "with the fraction (1 + 2i)/(3 - i) going to 1/10 + 7/10 i.")


def tri(c, r, f, k, top, side, dash):
    R, F, K = (0, 0), (1.0, 1.25), (2.0, 0)
    c.label(R, r, pos="center", size="small")
    c.label(F, f, pos="center", size="small")
    c.label(K, k, pos="center", size="small")
    c.arrow((0.15, 0.22), (0.82, 1.05), color="ink", width=style.CTRL)
    c.arrow((0.3, 0), (1.72, 0), color="ink", width=style.CTRL)
    c.arrow((1.18, 1.05), (1.85, 0.22), color="accent", width=style.VECTOR, dash="dashed")
    c.label((0.42, 0.68), top, pos="left", size="scriptsize", gap=3)
    c.label((1.0, 0), side, pos="below", size="scriptsize", gap=3)
    c.label((1.58, 0.68), dash, pos="right", size="scriptsize", color="accent", gap=3)


@figure("a4-idom-universal", size=(FULL, 1.6), panels=2, alt=ALT)
def universal(L, Rp):
    tri(L, "R", r"\operatorname{Frac} R", "K", r"a \mapsto \tfrac{a}{1}", r"\varphi \text{ injective}",
        r"\Phi(\tfrac{a}{b}) = \varphi(a)\varphi(b)^{-1}")
    tri(Rp, r"\mathbb{Z}[i]", r"\mathbb{Q}(i)", r"\mathbb{C}", r"a \mapsto \tfrac{a}{1}", r"\text{inclusion}",
        r"\tfrac{1+2i}{3-i} \mapsto \tfrac{1}{10} + \tfrac{7}{10}i")
