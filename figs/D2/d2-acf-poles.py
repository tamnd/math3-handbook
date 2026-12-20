"""D2, Chapter 11, fig:acf-poles. The roots of three denominators, with the unit circle.

The method: the program finds the roots of 1 - x - x^2, of (1 - x)(1 - x^2)(1 - x^3) and of 1 - 4x^2 + x^4 in closed
form, checks that each is a root, and checks the claims of the caption: one dominant root 1/phi; roots of modulus 1
only, with the root 1 of multiplicity 3; two dominant roots +-sqrt(2 - sqrt 3) = +-0.5176. The dominant roots are
coloured.
"""

import cmath
import math

from mhb.figlib import FULL, figure, style

PHI = (1 + math.sqrt(5)) / 2
W = cmath.exp(2j * math.pi / 3)
A = math.sqrt(2 - math.sqrt(3))
B = math.sqrt(2 + math.sqrt(3))
PANELS = [
    (lambda x: 1 - x - x * x, [(1 / PHI, 1), (-PHI, 1)]),
    (lambda x: (1 - x) * (1 - x * x) * (1 - x ** 3), [(1, 3), (-1, 1), (W, 1), (W.conjugate(), 1)]),
    (lambda x: 1 - 4 * x * x + x ** 4, [(A, 1), (-A, 1), (B, 1), (-B, 1)]),
]
for f, roots in PANELS:
    for r, _ in roots:
        assert abs(f(complex(r))) < 1e-12
assert round(A, 3) == 0.518 and abs(1 / PHI - 0.618) < 1e-3
DOMINANT = [[1 / PHI], [1], [A, -A]]

ALT = ("Three panels, each the complex plane from -2.2 to 2.2 with the unit circle dashed and the roots of a "
       "polynomial as dots. Left: the roots 0.618, coloured, and -1.618 of 1 - x - x squared. Middle: the roots of "
       "(1 - x)(1 - x squared)(1 - x cubed), all on the unit circle: 1, coloured and marked with multiplicity 3, "
       "-1 with multiplicity 2, and the two cube roots of unity other than 1. Right: the four real roots of "
       "1 - 4 x squared + x to the fourth, plus and minus 0.518, coloured, and plus and minus 1.932.")


@figure("d2-acf-poles", size=(FULL, 1.9), panels=3, alt=ALT)
def poles(*cs):
    names = [r"1 - x - x^2", r"(1-x)(1-x^2)(1-x^3)", r"1 - 4x^2 + x^4"]
    mult = [{}, {1: "3", -1: "2"}, {}]
    for c, (f, roots), dom, name, mu in zip(cs, PANELS, DOMINANT, names, mult):
        c.segment((-2.2, 0), (2.2, 0), color="muted", width=style.AXIS)
        c.segment((0, -2.2), (0, 2.2), color="muted", width=style.AXIS)
        c.circle((0, 0), 1, color="muted", dash="dashed", width=style.CTRL)
        for r, _ in roots:
            z = complex(r)
            isdom = any(abs(z - d) < 1e-9 for d in dom)
            c.point((z.real, z.imag), color="series1" if isdom else "ink", r=2.0 if isdom else 1.7)
            if isdom:
                c.circle((z.real, z.imag), 0.22, color="series1", width=style.VECTOR)
            key = round(z.real) if abs(z.imag) < 1e-9 and abs(abs(z.real) - 1) < 1e-9 else None
            if key in mu:
                c.label((z.real, z.imag), mu[key], pos="above right", size="scriptsize", gap=7.5 if isdom else 2.2)
        c.caption = f"${name}$"
