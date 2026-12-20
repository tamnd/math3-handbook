"""A6, Chapter 12, fig:jrad-nakayama. M = (Z/4)^2, its submodule JM = 2M, and the quotient (Z/2)^2.

The program checks that J(Z/4) = (2), so JM = 2M has the 4 points with both coordinates even. It checks that u = (1, 2)
and v = (2, 3) map to the basis (1, 0), (0, 1) of M/JM, and that the 16 combinations au + bv are all of M, as
cor:jrad-lift-generators says. The determinant of u, v is 3 - 4 = -1, a unit of Z/4.
"""

from itertools import product

from mhb.figlib import FULL, figure

M4 = list(product(range(4), repeat=2))
JM = {(2 * a % 4, 2 * b % 4) for a, b in M4}
assert JM == {(a, b) for a, b in M4 if a % 2 == 0 and b % 2 == 0} and len(JM) == 4
assert {x for x in range(4) if all((1 - r * x) % 4 in (1, 3) for r in range(4))} == {0, 2}
u, v = (1, 2), (2, 3)
assert (u[0] % 2, u[1] % 2) == (1, 0) and (v[0] % 2, v[1] % 2) == (0, 1)
assert {((a * u[0] + b * v[0]) % 4, (a * u[1] + b * v[1]) % 4) for a, b in M4} == set(M4)
assert (u[0] * v[1] - u[1] * v[0]) % 4 == 3

ALT = ("Left: a 4 by 4 grid of dots for the 16 elements of Z mod 4 squared, with coordinates 0 to 3. The four dots "
       "with both coordinates even, the submodule J M = 2 M, are in the accent colour. The dots u at 1 comma 2 and v "
       "at 2 comma 3 are labelled. An arrow labelled mod J M leads right to a 2 by 2 grid for Z mod 2 squared, where u "
       "goes to 1 comma 0 and v to 0 comma 1, a basis.")

D = 0.42


@figure("a6-jrad-nakayama", size=(FULL, 2.2), alt=ALT)
def nakayama(c):
    for a, b in M4:
        p = (a * D, b * D)
        if (a, b) in JM:
            c.point(p, color="accent", r=2.3)
        else:
            c.point(p, r=1.7)
    for k in range(4):
        c.label((k * D, -0.3), str(k), pos="center", size="scriptsize", color="muted")
        c.label((-0.3, k * D), str(k), pos="center", size="scriptsize", color="muted")
    c.label((u[0] * D, u[1] * D), "u", pos="above right", size="footnotesize")
    c.label((v[0] * D, v[1] * D), "v", pos="above right", size="footnotesize")
    c.label((1.5 * D, 3 * D + 0.4), r"M = (\mathbb{Z}/4)^2", pos="center", size="footnotesize")
    x1 = 3 * D + 2.4
    c.arrow((3 * D + 0.9, 1.5 * D), (x1 - 0.5, 1.5 * D), color="muted", label=r"\bmod JM", pos="above", at=0.5)
    E = 0.84
    for a, b in product(range(2), repeat=2):
        c.point((x1 + a * E, 0.4 * D + b * E), color="accent" if (a, b) == (0, 0) else "ink", r=2.0)
    c.label((x1 + 1 * E, 0.4 * D), r"\bar u", pos="right", size="footnotesize")
    for k in range(2):
        c.label((x1 + k * E, 0.4 * D - 0.3), str(k), pos="center", size="scriptsize", color="muted")
        c.label((x1 - 0.55, 0.4 * D + k * E), str(k), pos="center", size="scriptsize", color="muted")
    c.label((x1, 0.4 * D + E), r"\bar v", pos="above right", size="footnotesize")
    c.label((x1 + 0.5 * E, 3 * D + 0.4), r"M/JM \cong (\mathbb{Z}/2)^2", pos="center", size="footnotesize")
