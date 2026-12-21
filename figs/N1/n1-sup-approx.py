"""N1, Chapter 1, fig:reals-sup-approx. The approximation property of the supremum.

A = {1 - 1/n}, sup A = 1. For eps = 0.3 and eps = 0.1 the band (1 - eps, 1] is shaded, and the first element of A
in the band is marked: 3/4 and 10/11. The method: the program finds the least n with 1 - 1/n > 1 - eps and checks
that the elements before it are outside the band.
"""

from fractions import Fraction

from mhb.figlib import FULL, MARK, figure, style

A = [1 - Fraction(1, n) for n in range(1, 81)]
EPS = [Fraction(3, 10), Fraction(1, 10)]


def first_in(eps):
    return next(a for a in A if a > 1 - eps)


assert first_in(EPS[0]) == Fraction(3, 4) and first_in(EPS[1]) == Fraction(10, 11)
for e in EPS:
    assert all(a <= 1 - e for a in A if a < first_in(e))
S = 5.0
LO = Fraction(1, 2)

ALT = ("Two copies of a number line from 0.5 to 1 with the elements 1/2, 2/3, 3/4 and more of the set crowding "
       "toward 1. In the first a shaded band runs from 0.7 to 1 and the element 3/4 is marked in it. In the second "
       "the band runs from 0.9 to 1 and the element 10/11 is marked.")


def panel(c, eps, name):
    x = lambda t: float(t - LO) * S  # noqa: E731
    c.region([(x(1 - eps), -0.18), (x(1), -0.18), (x(1), 0.18), (x(1 - eps), 0.18)], color="accent", k=0.8)
    for t in (LO, 1 - eps, Fraction(1)):
        c.tick((x(t), 0), (0, 1), length=3.0)
    c.label((x(LO), -0.18), "0.5", pos="below", size="footnotesize", gap=2)
    c.label((x(1 - eps), -0.18), rf"1 - \varepsilon = {float(1 - eps):g}", pos="below left", size="footnotesize", gap=2)
    c.label((x(1), -0.18), "1", pos="below", size="footnotesize", gap=2)
    # the small dots crowd into a bar near 1; the line goes over them (same layer, drawn after) and under the
    # larger dots
    for a in A:
        if a >= LO and a.denominator >= 12:
            c.point((x(a), 0), r=0.7, color="muted")
    c.path([(x(LO) - 0.2, 0), (x(1) + 0.4, 0)], color="ink", width=style.AXIS, arrow="->", layer=MARK)
    for a in A:
        if a >= LO and a.denominator < 12:
            c.point((x(a), 0), r=1.3, color="muted")
    f = first_in(eps)
    c.point((x(f), 0), color="accent", r=2.0)
    c.label((x(f), 0.18), name, pos="above", color="accent", gap=2)
    c.caption = rf"$\varepsilon = {float(eps):g}$"


@figure("n1-sup-approx", size=(FULL, 1.05), panels=2, alt=ALT)
def sup_approx(a, b):
    panel(a, EPS[0], r"\tfrac{3}{4}")
    panel(b, EPS[1], r"\tfrac{10}{11}")
