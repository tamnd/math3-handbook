"""A11, Chapter 3, fig:jdgr-eigenspaces. Generalized eigenspaces of sigma f(x) = f(2x) on k[x, 1/x] and a product.

The program stores a Laurent polynomial as a dictionary from exponents to rational coefficients. It checks that
sigma(x^d) = 2^d x^d for d from -2 to 3, so x^d spans the eigenspace for 2^d, and that these six eigenvalues are
pairwise different, as they are in characteristic 0. It checks that the product of x and x^2 is x^3 and that
2 * 4 = 8, the eigenvalue of x^3, as the lemma on products says.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def sigma(f):
    return {d: c * Fraction(2) ** d for d, c in f.items()}


def mul(f, g):
    h = {}
    for d, a in f.items():
        for e, b in g.items():
            h[d + e] = h.get(d + e, 0) + a * b
    return {d: c for d, c in h.items() if c != 0}


DS = list(range(-2, 4))
for d in DS:
    assert sigma({d: Fraction(1)}) == {d: Fraction(2) ** d}
assert len({Fraction(2) ** d for d in DS}) == len(DS)
assert mul({1: Fraction(1)}, {2: Fraction(1)}) == {3: Fraction(1)}
assert Fraction(2) ** 1 * Fraction(2) ** 2 == Fraction(2) ** 3

ALT = ("A row of six boxes. Above the boxes are the names A_(1/4), A_(1/2), A_1, A_2, A_4 and A_8; inside them are "
       "the monomials x^(-2), x^(-1), 1, x, x^2 and x^3. Two curved arrows start under the boxes of x and x^2 and "
       "end under the box of x^3. Under them is the formula x times x^2 equals x^3.")

STEP = 1.3
NAMES = [r"A_{1/4}", r"A_{1/2}", r"A_1", r"A_2", r"A_4", r"A_8"]
MONO = [r"x^{-2}", r"x^{-1}", r"1", r"x", r"x^2", r"x^3"]


@figure("a11-jdgr-eigenspaces", size=(FULL * 0.9, 1.9), alt=ALT)
def eigenspaces(c):
    for i, (name, mono) in enumerate(zip(NAMES, MONO)):
        x = STEP * i
        c.rounded_rect(x - 0.45, -0.3, x + 0.45, 0.3, 0.08, color="ink", width=0.6)
        c.label((x, 0), mono, pos="center")
        c.label((x, 0.3), name, pos="above", gap=4, color="accent")
    x2, x4, x8 = STEP * 3, STEP * 4, STEP * 5
    c.path([(x2, -0.32), (x2 + 0.6, -0.95), (x8 - 0.6, -0.95), (x8 - 0.12, -0.34)], color="accent", width=0.8,
           arrow="->", smooth=True)
    c.path([(x4, -0.32), (x4 + 0.35, -0.6), (x8 - 0.02, -0.34)], color="accent", width=0.8, arrow="->",
           smooth=True)
    c.label((x4, -1.0), r"x \cdot x^2 = x^3", pos="below", gap=3, size="footnotesize")
