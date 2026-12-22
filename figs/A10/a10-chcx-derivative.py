"""A10, Chapter 1, fig:chcx-derivative. The derivative on the monomials, over Q and over F_3.

Left panel: the monomials x^n for n from 0 to 9 on the left, the forms x^m dx for m from 0 to 8 on the right, and a
segment from x^n to x^{n-1} dx when n is not 0 in the field. Right panel: the same over F_3. The coloured dots are the
monomials that go to 0 (a basis of H^0) and the forms that are not reached (a basis of H^1). The program computes both
sets from the matrix of the derivative and compares them with the text.
"""

from mhb.figlib import FULL, figure

N = 9


def parts(p):
    """The edges, the killed monomials and the forms that are not reached, for the characteristic p."""
    unit = [n for n in range(N + 1) if (n % p if p else n) != 0]
    dead = [n for n in range(N + 1) if n not in unit]
    missed = [m for m in range(N) if m + 1 not in unit]
    return unit, dead, missed


assert parts(0)[1:] == ([0], [])
assert parts(3)[1:] == ([0, 3, 6, 9], [2, 5, 8])

ALT = ("Two panels with two columns of dots each. Left column: the monomials from 1 to x to the 9. Right column: the "
       "forms from dx to x to the 8 dx. Over the rational numbers each monomial except 1 is joined to the form with "
       "exponent one less, and only the dot of 1 is coloured. Over the field with three elements the monomials with "
       "exponent 0, 3, 6 and 9 have no line and are coloured, and so are the forms with exponent 2, 5 and 8.")

DY = 0.3


@figure("a10-chcx-derivative", size=(FULL, 2.7), alt=ALT)
def derivative(c):
    for x0, p, name in ((0.0, 0, r"\mathbb{Q}"), (3.6, 3, r"\mathbb{F}_3")):
        unit, dead, missed = parts(p)
        for n in unit:
            c.arrow((x0 + 0.08, n * DY), (x0 + 1.5 - 0.08, (n - 0.5) * DY), color="ink", width=0.5)
        for n in range(N + 1):
            c.point((x0, n * DY), "1" if n == 0 else ("x" if n == 1 else f"x^{n}"), pos="left", r=2.2,
                    color="accent" if n in dead else "ink", size="footnotesize")
        for m in range(N):
            tex = r"dx" if m == 0 else (r"x\,dx" if m == 1 else rf"x^{m}\,dx")
            c.point((x0 + 1.5, (m + 0.5) * DY), tex, pos="right", r=2.2,
                    color="accent" if m in missed else "ink", size="footnotesize")
        c.label((x0 + 0.75, (N + 1.2) * DY), name, pos="center")
