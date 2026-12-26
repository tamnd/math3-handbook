"""N23, Chapter 1, fig:gmfn-contour. A Hankel contour with r = 1 and delta = 0.35, and a parabola.

H comes from infinity on the ray Arg t = -(pi - delta), goes on the circle |t| = r to the ray Arg t = pi - delta, and goes
back to infinity on it. The parabola is t = mu (iu + 1)^2 with mu = 1.6, for increasing u. The program checks that both
curves start below the real axis and end above it, that they do not meet the cut (-infinity, 0], and that the parabola is
mu (1 - u^2) + 2 i mu u.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R, DELTA, MU = 1.0, 0.35, 1.6
XMIN = -5.2


def parabola(u):
    return MU * (1j * u + 1) ** 2


FAR = -XMIN / math.cos(DELTA)
A = math.pi - DELTA
IN = [cmath.rect(FAR, -A), cmath.rect(R, -A)]
ARC = [cmath.rect(R, -A + 2 * A * _i / 120) for _i in range(121)]
OUT = [cmath.rect(R, A), cmath.rect(FAR, A)]
U = 1.45
PAR = [parabola(-U + 2 * U * _i / 240) for _i in range(241)]
for _c in (IN + ARC + OUT, PAR):
    assert _c[0].imag < 0 < _c[-1].imag
    assert all(abs(_t.imag) > 1e-9 or _t.real > 0 for _t in _c)
assert abs(parabola(0.7) - (MU * (1 - 0.49) + 2j * MU * 0.7)) < 1e-12
assert abs(PAR[0].real - XMIN) > 0.5

ALT = ("The complex plane with the negative real axis drawn thick. A solid curve comes from the lower left on a ray close to "
       "the negative real axis, goes around the origin on a circle of radius 1 against the clock, and goes back to the "
       "upper left on the mirror ray. A dashed parabola opens to the left and goes around the solid curve in the same "
       "direction.")


def xy(ts):
    return [(t.real, t.imag) for t in ts]


@figure("n23-gmfn-contour", size=(FULL * 0.72, 3.2), alt=ALT)
def contour(c):
    c.axes(XMIN, 2.4, -4.6, 4.6, xlabel=r"\operatorname{Re} t", ylabel=r"\operatorname{Im} t", xticks=[], yticks=[],
           over=0.3, zero="")
    c.segment((XMIN, 0), (0, 0), color="ink", width=2.2)
    c.point((0, 0), color="ink", r=2.0)
    c.path(xy(PAR), color="series2", width=1.0, dash="dashed")
    c.path(xy(IN + ARC + OUT), color="series1", width=1.4)
    for p, q in ((cmath.rect(3.6, -A), cmath.rect(3.2, -A)), (cmath.rect(3.2, A), cmath.rect(3.6, A)),
                 (cmath.rect(R, -0.75), cmath.rect(R, -0.55))):
        c.path(xy([p, q]), color="series1", width=1.4, arrow="->")
    for u in (-0.95, 0.85):
        c.path(xy([parabola(u), parabola(u + 0.1)]), color="series2", width=1.0, arrow="->")
    c.segment((0, 0), (math.cos(0.9), math.sin(0.9)), color="muted", width=0.7)
    c.label((0.45 * math.cos(0.9), 0.45 * math.sin(0.9)), "r", pos="below right", size="scriptsize", gap=1.5)
    c.arc((0, 0), 2.1, math.degrees(A), 180, color="muted", width=0.7)
    c.label((-2.1 * math.cos(DELTA / 2), 2.1 * math.sin(DELTA / 2)), r"\delta", pos="left", size="scriptsize", gap=2)
    c.label(xy([cmath.rect(3.0, -A)])[0], r"H_{r,\delta}", pos="below", size="footnotesize", color="series1", gap=4)
    c.label(xy([parabola(-0.9)])[0], r"t = \mu(iu + 1)^2", pos="below right", size="footnotesize", color="series2",
            gap=4)
