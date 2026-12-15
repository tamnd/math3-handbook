"""A2, Chapter 10, fig:form-finite-conic. The "circle" x^2 + y^2 = 1 over F_11 and over F_13.

Each panel is the p by p grid of F_p^2, with the coordinates 0, ..., p - 1. The solutions are coloured dots. Over
F_13 the number -1 = 5^2 is a square, and the points of the isotropic lines y = 5x and y = -5x (= 8x) are grey dots.
The method: the program counts the solutions, checks the count p + 1 for p = 11 and p - 1 for p = 13, and checks
that each point of an isotropic line has x^2 + y^2 = 0, so that none of them lies on the curve.
"""

from mhb.figlib import FULL, figure, style


def conic(p):
    return [(x, y) for x in range(p) for y in range(p) if (x * x + y * y) % p == 1]


C11, C13 = conic(11), conic(13)
assert len(C11) == 12 == 11 + 1 and len(C13) == 12 == 13 - 1
assert 5 * 5 % 13 == 13 - 1
ISO = [(x, (s * x) % 13) for s in (5, 8) for x in range(1, 13)]
assert all((x * x + y * y) % 13 == 0 for x, y in ISO)
assert not set(ISO) & set(C13)

ALT = ("Two square grids of small grey dots, 11 by 11 and 13 by 13. In each, 12 coloured dots mark the solutions of "
       "x squared plus y squared equal to 1, placed symmetrically. In the right grid, two lines of darker grey dots "
       "through the corner point 0 mark the isotropic lines.")


def grid(cv, p, pts, iso=()):
    cv.view(-0.8, p - 0.2, -0.8, p - 0.2)
    cv.path([(-0.5, -0.5), (p - 0.5, -0.5), (p - 0.5, p - 0.5), (-0.5, p - 0.5)], color="light",
            width=style.GRID, closed=True)
    for x in range(p):
        for y in range(p):
            if (x, y) in pts:
                cv.point((x, y), r=2.2, color="accent")
            elif (x, y) in iso or (x, y) == (0, 0) and iso:
                cv.point((x, y), r=1.6, color="muted")
            else:
                cv.point((x, y), r=0.6, color="light")
    for k in (0, p - 1):
        cv.label((k, -0.5), str(k), pos="below", size="scriptsize")
        cv.label((-0.5, k), str(k), pos="left", size="scriptsize")


@figure("a2-form-finite-conic", size=(FULL, 2.6), panels=2, alt=ALT)
def finite_conic(a, b):
    grid(a, 11, set(C11))
    a.caption = r"$p = 11$"
    grid(b, 13, set(C13), set(ISO))
    b.caption = r"$p = 13$"
