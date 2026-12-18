"""A5, Chapter 11, fig:aclo-opening. The real roots of small integer polynomials, by degree over Q.

All integer polynomials of degree 1 to 3 with every coefficient in {-2, ..., 2} and positive leading coefficient.
Rational roots are split off exactly by the rational root test; what is left is irreducible over Q (degree at most
3, no rational root), so its degree is the degree over Q of its roots. There are 187 distinct real roots, 7 of degree
1, 28 of degree 2 and 152 of degree 3, all in (-3, 3). The marks stand at the height of the degree. Liouville's
number, e and pi are marked on the axis as transcendental.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

from mhb.figlib import figure, tint


def peval(c, x):
    v = Fraction(0)
    for a in c:
        v = v * x + a
    return v


def split(c):
    """The rational roots of c (coefficients from the top) and the factor left over."""
    c = [Fraction(a) for a in c]
    rats = []
    while len(c) > 1:
        lc = math.lcm(*(a.denominator for a in c))
        ic = [int(a * lc) for a in c]
        found = None
        if ic[-1] == 0:
            found = Fraction(0)
        else:
            for p, q, s in itertools.product(range(1, abs(ic[-1]) + 1), range(1, abs(ic[0]) + 1), (1, -1)):
                if ic[-1] % p == 0 and ic[0] % q == 0 and peval(ic, Fraction(s * p, q)) == 0:
                    found = Fraction(s * p, q)
                    break
        if found is None:
            break
        rats.append(found)
        out = [c[0]]
        for a in c[1:-1]:
            out.append(out[-1] * found + a)
        c = out
    return rats, c


ROOTS = {}
for deg in (1, 2, 3):
    for cs in itertools.product(range(-2, 3), repeat=deg + 1):
        if cs[0] <= 0:
            continue
        rats, rest = split(cs)
        for r in rats:
            ROOTS[round(float(r), 9)] = 1
        if len(rest) > 1:
            for z in np.roots([float(a) for a in rest]):
                if abs(z.imag) < 1e-9:
                    ROOTS[round(float(z.real), 9)] = len(rest) - 1
COUNT = {d: sum(1 for v in ROOTS.values() if v == d) for d in (1, 2, 3)}
assert len(ROOTS) == 187 and COUNT == {1: 7, 2: 28, 3: 152}
assert -3 < min(ROOTS) and max(ROOTS) < 3
assert ROOTS[round((1 + math.sqrt(5)) / 2, 9)] == 2 and ROOTS[round((3 + math.sqrt(5)) / 2, 9)] == 2
assert ROOTS[0.5] == 1 and ROOTS[round(2 ** (1 / 3), 9)] == 3
LIOU = sum(10.0 ** -math.factorial(k) for k in range(1, 5))
assert abs(LIOU - 0.110001) < 1e-9

ALT = ("A horizontal axis from minus 3 to 3.5 with three rows of short vertical marks above it, at heights 1, 2 and "
       "3. The 7 marks at height 1 are the rational roots, the 28 at height 2 the quadratic irrationals, and the 152 "
       "at height 3 the roots of irreducible cubics. All marks lie between minus 3 and 3. Three points on the axis "
       "mark Liouville's number near 0.11, e near 2.72 and pi near 3.14 as hollow points.")


@figure("a5-aclo-opening", size=(5.1, 2.3), aspect="auto", alt=ALT)
def opening(c):
    c.number_line(-3, 3, step=1, over=0.55)
    for d in (1, 2, 3):
        c.segment((-3.2, d), (3.2, d), color="light", width=0.3)
        c.label((-3.25, d), rf"\deg {d}", pos="left", size="footnotesize", color="muted")
    for x, d in ROOTS.items():
        col = {1: "ink", 2: "accent", 3: tint("accent", 0.55)}[d]
        c.segment((x, d - 0.22), (x, d + 0.22), color=col, width=0.45)
    for x, name, pos in ((LIOU, "L", "above"), (math.e, "e", "above"), (math.pi, r"\pi", "above right")):
        c.point((x, 0), name, pos=pos, hollow=True, color="accent", size="footnotesize")
    c.view(-3.9, 3.7, -0.55, 3.4)
