"""N10, Chapter 13, fig:jul-real. The real axis of M above the attractors of x -> x^2 + c for real c.

Top: the part of M with |Im c| <= 0.3 over [-2.05, 0.3], as the inside of |f_c^60(0)| = 2 on a grid of 700 by 181
points (julkit). Below, on the same c axis, the bifurcation diagram: for 360 values of c in [-2, 1/4], the last 1000
points of the orbit of 0 after 2000 steps (julkit.real_attractor), marked on a grid of 360 by 180 cells over
[-2, 1/4] x [-2, 2] and drawn at the vertical scale 0.22. The dashed curves are the fixed points x = (1 -+ sqrt(1 -
4c))/2, and the light vertical lines mark c = -3/4, -5/4, -1.4012 and -1.75, where the attracting cycle of period 1
doubles to 2, 2 doubles to 4, the cascade ends (the centres -1.3107, -1.3815, ..., -1.4011 of periods 4, 8, ..., 128
of the Go package examples/N10/julia close in on it), and the cycle of period 3 is born. The program checks that the
attractor at c = -1 is the cycle 0, -1, that at c = -1.76 it has period 3, and that the grid points of the real axis in
the drawn set lie in [-2, 1/4].
"""

import math

import numpy as np
from chaokit import draw_cells
from julkit import modulus_field, outlines, plane, real_attractor

from mhb.figlib import FULL, figure, style
from mhb.figlib.tikz import tint

C0, C1 = -2.0, 0.25
MX0, MX1, MY = -2.05, 0.3, 0.3
CM = plane(MX0, MX1, -MY, MY, 700, 181)
FM = modulus_field(CM, CM, 59)
MSET = outlines(FM, 2.0, MX0, MX1, -MY, MY)
assert np.all(CM[90].imag == 0)
axis = CM[90][FM[90] <= 2].real
assert axis.min() >= -2 - 1e-9 and axis.max() <= 0.25

NX, NY = 360, 180
S, Y = 0.22, -0.82
MARKED = set()
for i in range(NX):
    c = C0 + (i + 0.5) * (C1 - C0) / NX
    for x in real_attractor(c, keep=1000):
        j = min(NY - 1, max(0, int((x + 2) / 4 * NY)))
        MARKED.add((i, j))
assert {round(x, 9) for x in real_attractor(-1.0)} == {0.0, -1.0}
assert len({round(x, 6) for x in real_attractor(-1.76)}) == 3
LINES = (-0.75, -1.25, -1.4012, -1.75)
TICKS = [(-2.0, "-2"), (-1.0, "-1"), (-0.75, "-3/4"), (0.0, "0"), (0.25, "1/4")]

ALT = ("Top: a thin strip of the Mandelbrot set along the real axis, the cardioid on the right, a disc, smaller "
       "discs and a spike to -2. Bottom, on the same horizontal axis: a bifurcation diagram whose single curve from "
       "the right splits at -3/4, again below the next disc, and turns into dark bands near -2. A dashed curve marks "
       "the two fixed points. Four light vertical lines join the splittings, the start of the bands and the wide "
       "white window to the strip above.")


@figure("n10-jul-real", size=(FULL, 3.5), aspect="equal", alt=ALT)
def real(c):
    c.view(MX0, MX1, Y - 2 * S - 0.25, MY)
    for t in LINES:
        c.segment((t, MY), (t, Y - 2 * S), color="light", width=style.AXIS)
    c.segment((-2, 0), (-1.4, 0), color=tint("ink", 0.5), width=0.7)      # the spike, too thin for the grid
    for s in MSET:
        c.path(s, color=None, closed=True, fill=tint("ink", 0.5))
    draw_cells(c, MARKED, C0, C1, Y - 2 * S, Y + 2 * S, NX, NY, color="ink", k=0.0)
    for sign in (-1, 1):
        pts = [(t, Y + S * (1 + sign * math.sqrt(1 - 4 * t)) / 2) for t in [C0 + k * (C1 - C0) / 200
                                                                             for k in range(201)]]
        c.path(pts, color="accent", width=style.CTRL, dash="dashed")
    c.line((C0, Y - 2 * S), (C1, Y - 2 * S), color="muted", width=style.AXIS)
    for t, s in TICKS:
        c.tick((t, Y - 2 * S), length=3)
        c.label((t, Y - 2 * S), s, pos="below", size="footnotesize")
    c.label((MX0, 0.2), "M", pos="right", size="footnotesize")
    c.arrow((MX1 - 0.01, Y - 2 * S), (MX1 - 0.01, Y + 2 * S), color="muted", width=style.AXIS)
    c.label((MX1 - 0.01, Y + 2 * S), "x", pos="left", size="footnotesize")
