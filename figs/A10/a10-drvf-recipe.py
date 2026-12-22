"""A10, Chapter 4, fig:drvf-recipe. Resolve, apply F, take cohomology, for F(M) = {m : 2m = 0} and M = Z.

Columns are the degrees 0, 1, 2. The program checks the elements of order two of Q/Z among the fractions with small
denominators.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

qz = {Fraction(a, b) for b in range(1, 13) for a in range(b)}
assert {x for x in qz if (2 * x) % 1 == 0} == {Fraction(0), Fraction(1, 2)}

ALT = ("Three rows over the degrees 0, 1 and 2. Top row: Z in gray, then Q, Q modulo Z and 0. Middle row, after "
       "applying F: 0, the group with the elements 0 and one half, and 0. Bottom row, the cohomology: 0, a colored "
       "Z modulo 2, and 0.")

X = [1.7, 3.6, 5.3]
ROWS = [(2.2, "I", [r"\mathbb{Q}", r"\mathbb{Q}/\mathbb{Z}", "0"]),
        (1.1, "F(I)", ["0", r"\{0, \tfrac{1}{2}\}", "0"]),
        (0.0, "H^i(F(I))", ["0", r"\mathbb{Z}/2", "0"])]


@figure("a10-drvf-recipe", size=(FULL, 2.4), alt=ALT)
def recipe(c):
    for x, i in zip(X, "012"):
        c.label((x, 2.75), "i=" + i, pos="center", color="muted", size="footnotesize")
    for y, name, terms in ROWS:
        c.label((-0.9, y), name, pos="center")
        for k, t in enumerate(terms):
            c.label((X[k], y), t, pos="center", color="accent" if t == r"\mathbb{Z}/2" else "ink")
            if k < 2 and y > 0:
                c.arrow((X[k] + 0.45, y), (X[k + 1] - 0.45, y), color="ink", width=0.6)
    c.label((0.25, 2.2), r"\mathbb{Z}", pos="center", color="muted")
    c.arrow((0.5, 2.2), (X[0] - 0.3, 2.2), color="muted", width=0.6)
    c.arrow((-0.9, 1.92), (-0.9, 1.38), color="ink", width=0.6, label="F", pos="right", at=0.5)
    c.arrow((-0.9, 0.82), (-0.9, 0.28), color="ink", width=0.6, label="H", pos="right", at=0.5)
