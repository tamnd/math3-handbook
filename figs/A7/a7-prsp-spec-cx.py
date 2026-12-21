"""A7, Chapter 1, fig:prsp-spec-cx. Spec C[x] as the plane of complex numbers with one extra generic point.

The program checks that i and -i are the roots of x^2 + 1, so that x^2 + 1 = (x - i)(x + i) vanishes at the two
marked closed points and at no other closed point.
"""

from mhb.figlib import WIDE, figure, tint

ROOTS = [1j, -1j]
assert all(abs(z * z + 1) < 1e-12 for z in ROOTS)
A = complex(1.4, 0.6)
assert abs(A * A + 1) > 1   # the unmarked point (x - a) is not a zero of x^2 + 1

ALT = ("A light square with faint axes, the complex plane, labeled (0) in its corner for the generic point. Two dots "
       "on the vertical axis at i and -i are labeled (x - i) and (x + i), the zeros of x^2 + 1. A third dot is "
       "labeled (x - a), a closed point for a complex number a.")

COL = "accent"
R = 1.6


@figure("a7-prsp-spec-cx", size=(WIDE * 0.7, 1.9), alt=ALT)
def spec_cx(c):
    c.region([(-R, -R), (R, -R), (R, R), (-R, R)], color=COL, k=0.88)
    c.segment((-R, 0), (R, 0), color="muted", width=0.4)
    c.segment((0, -R), (0, R), color="muted", width=0.4)
    c.label((R, R), "(0)", pos="below left", size="footnotesize")
    for z, name in zip(ROOTS, ("(x - i)", "(x + i)")):
        c.point((z.real, z.imag), color=COL)
        c.label((z.real, z.imag), name, pos="left", size="footnotesize")
    c.point((A.real, A.imag), color=COL)
    c.label((A.real, A.imag), "(x - a)", pos="below", size="footnotesize")
