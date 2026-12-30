"""F10, Chapter 4, fig:gira-descent. The double cover of the circle glued from two arcs.

U_1 is the circle without -1, with z = e^{it} for t in (-pi, pi); U_2 is the circle without 1, with t in (0, 2 pi).
On each U_i the sections are s_i^{+-}(e^{it}) = +- e^{it/2}. The program samples the upper half V_+ and the lower
half V_- of the overlap, and checks that s_1^+ = s_2^+ and s_1^- = s_2^- on V_+, and that s_1^+ = s_2^- and
s_1^- = s_2^+ on V_-. Panel (b) draws the four sections as four arcs and joins the copies that agree.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def t1(z):
    return cmath.phase(z)                          # in (-pi, pi]


def t2(z):
    t = cmath.phase(z)
    return t if t > 0 else t + 2 * math.pi         # in (0, 2 pi]


def sec(i, sign, z):
    return sign * cmath.exp(0.5j * (t1(z) if i == 1 else t2(z)))


GLUE = {"+": {(1, 1): (2, 1), (1, -1): (2, -1)}, "-": {(1, 1): (2, -1), (1, -1): (2, 1)}}
for half, ts in (("+", np.linspace(0.05, math.pi - 0.05, 40)), ("-", np.linspace(-math.pi + 0.05, -0.05, 40))):
    for t in ts:
        z = cmath.exp(1j * t)
        for (i, a), (j, b) in GLUE[half].items():
            assert abs(sec(i, a, z) - sec(j, b, z)) < 1e-12, (half, t)
            assert abs(sec(i, a, z) - sec(j, -b, z)) > 1.9      # the other copy is the opposite point
for t in np.linspace(-3.1, 3.1, 30):
    z = cmath.exp(1j * t)
    assert abs(sec(1, 1, z) ** 2 - z) < 1e-12 and abs(sec(2, 1, z) ** 2 - z) < 1e-12

ALT = ("Two panels. In the first, two arcs of a circle are drawn at two radii: the arc U 1 misses the leftmost point "
       "and the arc U 2 misses the rightmost point. The upper half is marked V plus and the lower half V minus. "
       "In the second, four arcs at four radii stand for the two copies of each arc. Over the upper half, dashed "
       "lines join each copy of U 1 to the copy of U 2 with the same sign. Over the lower half, dashed lines join "
       "each copy of U 1 to the copy of U 2 with the other sign.")

GAP = 9.0


@figure("f10-gira-descent", size=(FULL * 0.9, 2.3), panels=2, alt=ALT)
def descent(a, b):
    for c in (a, b):
        c.view(-2.0, 2.0, -1.9, 1.9)
    a.arc((0, 0), 1.0, -180 + GAP, 180 - GAP, color="accent", width=1.3)
    a.arc((0, 0), 1.35, GAP, 360 - GAP, color="ink", width=1.3)
    a.point((-1.0, 0), color="accent", hollow=True, r=1.8)
    a.point((1.35, 0), color="ink", hollow=True, r=1.8)
    a.label((-0.62, 0.0), "U_1", pos="center", color="accent", size="footnotesize")
    a.label((1.72, 0.0), "U_2", pos="center", size="footnotesize")
    a.label((0, 1.35), "V_+", pos="above", size="footnotesize")
    a.label((0, -1.35), "V_-", pos="below", size="footnotesize")
    a.caption = "two arcs and their overlap"
    R = {(1, 1): 0.75, (2, 1): 1.05, (1, -1): 1.35, (2, -1): 1.65}
    TEX = {(1, 1): "s_1^+", (1, -1): "s_1^-", (2, 1): "s_2^+", (2, -1): "s_2^-"}
    for (i, sgn), r in R.items():
        if i == 1:
            b.arc((0, 0), r, -180 + GAP, 180 - GAP, color="accent", width=1.1)
        else:
            b.arc((0, 0), r, GAP, 360 - GAP, color="ink", width=1.1)
    for k, ((i, sgn), r) in enumerate(R.items()):
        b.label((r * math.cos(math.radians(-12 if i == 1 else 192)), r * math.sin(math.radians(-12 if i == 1 else 192))),
                TEX[(i, sgn)], pos="center", size="scriptsize", halo=True,
                color="accent" if i == 1 else "ink")
    for half, angs in (("+", (60, 120)), ("-", (-60, -120))):
        for ang, ((i, a1), (j, b1)) in zip(angs, GLUE[half].items()):
            th = math.radians(ang)
            r0, r1 = R[(i, a1)], R[(j, b1)]
            p, q = (r0 * math.cos(th), r0 * math.sin(th)), (r1 * math.cos(th), r1 * math.sin(th))
            b.segment(p, q, color="muted", dash="dashed", width=0.8)
            b.point(p, color="accent", r=1.5)
            b.point(q, color="ink", r=1.5)
    b.caption = "two copies of each, glued"
