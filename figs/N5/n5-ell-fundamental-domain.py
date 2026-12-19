"""N5, Chapter 13, fig:ell-fundamental-domain.

The fundamental domain F = {tau : |Re tau| <= 1/2, |tau| >= 1} of the modular group in the upper half plane, cut at
Im tau = 2.3, with its images T(F) = F + 1 and T^{-1}(F) = F - 1 and S(F), where S(tau) = -1/tau. The region S(F) is the
curved triangle with corners 0, rho = e^{2 pi i/3} and -conj(rho) = e^{pi i/3}, bounded by the unit circle and the
circles |tau + 1| = 1 and |tau - 1| = 1. The points i and rho are marked.

The method: the program maps sample points of F under S and checks that they satisfy |tau| <= 1, |tau + 1| >= 1 and
|tau - 1| >= 1, and that every sample of F has imaginary part at least sqrt(3)/2.
"""

import cmath
import math

from mhb.figlib import FULL, figure

RHO = cmath.exp(2j * math.pi / 3)
TOP = 2.3
for i in range(1, 30):
    for j in range(1, 30):
        t = complex(-0.5 + i / 30, 0.5 + 2.5 * j / 30)
        if abs(t) < 1:
            continue
        assert t.imag >= math.sqrt(3) / 2 - 1e-12
        s = -1 / t
        assert abs(s) <= 1 + 1e-12 and abs(s + 1) >= 1 - 1e-12 and abs(s - 1) >= 1 - 1e-12


def arc(c, r, a0, a1, n=60):
    return [(c + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), r * math.sin(math.radians(a0 + (a1 - a0) * k / n)))
            for k in range(n + 1)]


F = [(0.5, TOP), (-0.5, TOP)] + arc(0, 1, 120, 60)
SF = arc(0, 1, 60, 120) + arc(-1, 1, 60, 0) + arc(1, 1, 180, 120)

ALT = ("The upper half plane with the real axis marked from -2 to 2. A vertical strip of width 1 over the arc of the "
       "unit circle between rho and its mirror image is shaded and labelled F; the strips to its right and left are "
       "shaded in another colour and labelled T(F) and T^{-1}(F). Below F, a curved triangle with corners 0, rho and "
       "the mirror image of rho is shaded in a third colour and labelled S(F). The points i and rho are marked.")


def shift(pts, d):
    return [(x + d, y) for x, y in pts]


@figure("n5-ell-fundamental-domain", size=(FULL * 0.75, 2.3), alt=ALT)
def fd(c):
    c.view(-2.2, 2.3, -0.35, TOP + 0.15)
    c.segment((-2.1, 0), (2.1, 0), color="ink", width=0.6)
    c.region(F, color="series1")
    c.region(shift(F, 1), color="series2")
    c.region(shift(F, -1), color="series2")
    c.region(SF, color="series3", edge="series3")
    for d, col in ((0, "series1"), (1, "series2"), (-1, "series2")):
        c.curve(shift(arc(0, 1, 120, 60), d), color=col, width=0.9)
        c.segment((d - 0.5, math.sqrt(3) / 2), (d - 0.5, TOP), color=col, width=0.9)
        c.segment((d + 0.5, math.sqrt(3) / 2), (d + 0.5, TOP), color=col, width=0.9)
    c.curve(arc(0, 1, 0, 180, 120), color="muted", width=0.4)
    c.curve(arc(1, 1, 90, 180), color="muted", width=0.4)
    c.curve(arc(-1, 1, 0, 90), color="muted", width=0.4)
    for v in (-2, -1, 0, 1, 2):
        c.tick((v, 0), (0, 1))
        c.label((v, 0), str(v), pos="below", size="footnotesize", gap=2.6)
    c.label((0, 1.7), "F", pos="center")
    c.label((1, 1.7), "T(F)", pos="center")
    c.label((-1, 1.7), "T^{-1}(F)", pos="center")
    c.label((0, 0.62), "S(F)", pos="center", size="footnotesize")
    c.point((0, 1), "i", pos="above")
    c.point((RHO.real, RHO.imag))
    c.label((RHO.real, RHO.imag), r"\rho", pos="left", halo=True)  # between two arcs
