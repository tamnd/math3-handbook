"""N23, Chapter 5, fig:asxp-sectors. A sector, a smaller closed sector, and the circle for the estimate of a derivative.

The angles are alpha = -40, beta = 65, alpha' = -15 and beta' = 40 degrees, and eps = sin(25 degrees)/2 = 0.21. The program
checks that the circle |w - z| = eps |z| with arg z = beta' is in the larger sector and outside |z| = R.
"""

import cmath
import math

from mhb.figlib import FULL, figure

A, B, A1, B1 = -40, 65, -15, 40
R, TOP, Z = 1.0, 4.0, 2.6
EPS = math.sin(math.radians(min(B - B1, A1 - A))) / 2
assert round(EPS, 2) == 0.21
CENTER = cmath.rect(Z, math.radians(B1))
for _k in range(360):
    _w = CENTER + cmath.rect(EPS * Z, math.radians(_k))
    assert A < math.degrees(cmath.phase(_w)) < B and R < abs(_w) < TOP


def at(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def ring(a, b):
    return [at(R, t) for t in range(a, b + 1)] + [at(TOP, t) for t in range(b, a - 1, -1)]


ALT = ("A light ring sector between the directions -40 and 65 degrees, outside a small circle around 0. Inside it a darker "
       "sector between -15 and 40 degrees. A point z is on the upper border of the dark sector. The circle around it "
       "is partly in the dark sector and partly in the light one, and it does not reach the border of the light sector.")


@figure("n23-asxp-sectors", size=(FULL * 0.38, 2.9), alt=ALT)
def sectors(c):
    c.region(ring(A, B), color="series1", k=0.86)
    c.region(ring(A1, B1), color="series1", k=0.62)
    c.arrow((-0.4, 0), (4.5, 0), color="muted", width=0.6)
    c.arrow((0, -2.7), (0, 3.9), color="muted", width=0.6)
    c.arc((0, 0), R, A, B, color="ink", width=0.7)
    for t, name in ((A, r"\alpha"), (B, r"\beta"), (A1, r"\alpha'"), (B1, r"\beta'")):
        inner = t in (A1, B1)
        c.segment(at(0 if not inner else R, t), at(TOP, t), color="series1", width=0.9, dash="solid" if inner else "dashed")
        c.label(at(TOP, t), name, pos=t, size="footnotesize", gap=2)
    p = (CENTER.real, CENTER.imag)
    c.circle(p, EPS * Z, color="series2", width=1.1)
    c.point(p, "z", pos="below right", r=1.7, size="footnotesize")
    c.label(at(R, -28), "R", pos=152, size="footnotesize", gap=2)
