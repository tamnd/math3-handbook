"""A3, Chapter 3, fig:hom-first-isomorphism. The triangle of the first isomorphism theorem.

A homomorphism phi from G onto its image factors as the quotient map pi : G -> G/ker phi followed by the isomorphism
phi-bar, with phi = phi-bar pi. The right panel is the case of the determinant on GL_n(R), whose kernel is SL_n(R) and
whose image is the group of nonzero reals. The program checks the factorization on 2 by 2 diagonal matrices with
entries in {1, 2, 3}: two matrices lie in the same coset of SL_2 exactly when they have the same determinant.
"""

from itertools import product

from mhb.figlib import FULL, figure

DIAG = list(product([1, 2, 3], repeat=2))
for (a, b), (c, d) in product(DIAG, DIAG):
    same_coset = (a * b) / (c * d) == 1          # A B^(-1) lies in SL_2 exactly when det A = det B
    assert same_coset == (a * b == c * d)

ALT = ("Two commutative triangles. Left: G at the top left, G mod the kernel of phi at the bottom left, and the image "
       "of phi at the right. An arrow phi goes from G to the image, an arrow pi goes down from G to the quotient, and "
       "an arrow phi bar, marked as an isomorphism, goes from the quotient to the image. Right: the same triangle with "
       "GL n of R, GL n mod SL n, and the nonzero reals, with the arrow det.")


def triangle(c, top, low, right, f, fbar):
    A, B, C = (0, 1.3), (0, 0), (2.3, 0.65)
    c.label(A, top, pos="center", size="footnotesize")
    c.label(B, low, pos="center", size="footnotesize")
    c.label(C, right, pos="center", size="footnotesize")
    c.arrow((0.45, 1.22), (1.95, 0.78), color="ink", width=0.8)
    c.label((1.2, 1.0), f, pos="above", size="scriptsize")
    c.arrow((0, 1.05), (0, 0.25), color="ink", width=0.8)
    c.label((0, 0.65), r"\pi", pos="left", size="scriptsize")
    c.arrow((0.6, 0.08), (1.95, 0.52), color="series1", width=1.0)
    c.label((1.25, 0.3), fbar, pos="below right", size="scriptsize", color="series1")


@figure("a3-hom-first-isomorphism", size=(FULL, 1.7), panels=2, alt=ALT)
def first(a, b):
    triangle(a, "G", r"G/\ker\varphi", r"\operatorname{im}\varphi", r"\varphi", r"\bar\varphi, \ \cong")
    a.caption = r"$\varphi = \bar\varphi \circ \pi$"
    triangle(b, r"\mathrm{GL}_n(\mathbb{R})", r"\mathrm{GL}_n/\mathrm{SL}_n", r"\mathbb{R}^\times", r"\det",
             r"\cong")
    b.caption = "the determinant"
