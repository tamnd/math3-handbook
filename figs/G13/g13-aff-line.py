"""G13, Chapter 2, fig:aff-line. The affine line over C, and over R as the plane folded along the real axis.

A closed point of Spec C[x] is a complex number. A closed point of Spec R[x] is a real number or a pair of conjugate
numbers. The program checks that the marked polynomials have the marked zeros.
"""

from mhb.figlib import FULL, figure, tint

Z = complex(1, 1)
assert Z * Z - 2 * Z + 2 == 0 and Z.conjugate() ** 2 - 2 * Z.conjugate() + 2 == 0     # x^2 - 2x + 2
R = -1.2
L, H = 2.3, 1.7

ALT = ("Left, the complex plane as the closed points of Spec C[x], with the points -1.2, 1 + i and 1 - i marked as three "
       "points. Right, only the upper half of the plane, as the closed points of Spec R[x]. The edge of the half plane "
       "is the real line with the point -1.2, and 1 + i is marked inside as one point with the ideal (x^2 - 2x + 2). In "
       "each picture a large hollow dot outside of the plane stands for the generic point.")


@figure("g13-aff-line", size=(FULL, 2.3), panels=2, alt=ALT)
def line(a, b):
    for c, low, name in ((a, -H, "C"), (b, 0, "R")):
        c.polygon([(-L, low), (L, low), (L, H), (-L, H)], color=None, fill=tint("accent", 0.88))
        c.segment((-L, 0), (L, 0), color="accent", width=1.4 if name == "R" else 0.6)
        c.point((R, 0), color="ink")
        c.point((Z.real, Z.imag), color="ink")
        c.point((-L + 0.1, H + 0.55), color="accent", hollow=True, r=3.4)
        c.label((-L + 0.25, H + 0.55), "(0)", pos="right", size="footnotesize", color="accent")
        c.text((0, -H - 0.35), rf"$\operatorname{{Spec}}\mathbb{{{name}}}[x]$", size="small")
    a.label((R, 0), "(x + 1.2)", pos="below", size="footnotesize")
    a.label((Z.real, Z.imag), "(x - 1 - i)", pos="above", size="footnotesize")
    a.point((Z.real, -Z.imag), color="ink")
    a.label((Z.real, -Z.imag), "(x - 1 + i)", pos="below", size="footnotesize")
    b.label((R, 0), "(x + 1.2)", pos="below", size="footnotesize")
    b.label((Z.real, Z.imag), "(x^2 - 2x + 2)", pos="above", size="footnotesize")
