"""G9, Chapter 1, fig:msrd-cusp. The map f(x, y) = (x, y^3 - 3xy), its critical points and its critical values.

The derivative of the second coordinate by y is 3y^2 - 3x, so the critical points form the parabola x = y^2, with the
values (y^2, -2y^3). Marked are the point (1.4, 1) with three preimages and the point (-1/2, 1) with one. The program
finds the preimages as the real roots of y^3 - 3ay - b and compares their number with the sign of 4a^3 - b^2.
"""

import numpy as np

from mhb.figlib import FULL, figure


def roots(a, b):
    r = np.roots([1, 0, -3 * a, -b])
    return sorted(z.real for z in r if abs(z.imag) < 1e-9)


for a in np.linspace(-1.05, 2.05, 24):
    for b in np.linspace(-3.03, 3.07, 25):
        assert len(roots(a, b)) == (3 if b * b < 4 * a ** 3 else 1)
P, Q = (1.4, 1.0), (-0.5, 1.0)
IN, OUT = roots(*P), roots(*Q)
assert len(IN) == 3 and len(OUT) == 1
for y in IN:
    assert np.isclose(y ** 3 - 3 * P[0] * y, P[1])
T = np.linspace(-1.42, 1.42, 285)
FOLD = [(t * t, t) for t in T]
VALUES = [(t * t, -2 * t ** 3) for t in T]
for (x, y), (u, v) in zip(FOLD, VALUES):
    assert np.allclose([x, y ** 3 - 3 * x * y], [u, v]) and abs(3 * y * y - 3 * x) < 1e-12

ALT = ("Two panels. On the left, the plane with a parabola that opens to the right, the critical points. Three points lie on "
       "a vertical line, one inside the parabola and two outside, and one more point lies on the left. On the right, a "
       "curve with a cusp at the origin that opens to the right, the critical values. One point inside the cusp is the "
       "image of the three points, and one point outside is the image of the fourth.")


@figure("g9-msrd-cusp", size=(FULL, 2.9), panels=2, share=False, aspect="auto", alt=ALT)
def cusp(a, b):
    a.view(-1.2, 2.5, -2.3, 2.3)
    b.view(-1.2, 2.5, -4.1, 4.1)
    a.axes(-1.1, 2.3, -2.15, 2.15, xlabel="x", ylabel="y")
    b.axes(-1.1, 2.3, -3.8, 3.8, xlabel="u", ylabel="v")
    a.curve(FOLD, color="series1")
    b.curve(VALUES, color="series1")
    a.segment((P[0], -2.1), (P[0], 2.25), color="muted", width=0.6, dash="dashed")
    b.segment((P[0], -3.6), (P[0], 3.7), color="muted", width=0.6, dash="dashed")
    for y in IN:
        a.point((P[0], y), color="series2")
    b.point(P, color="series2")
    a.point((Q[0], OUT[0]), color="series3")
    b.point(Q, color="series3")
    a.label((2.05, 1.38), "x = y^2", pos="below", color="series1", size="footnotesize", gap=9)
    b.label((1.8, 1.0), "3", color="series2")
    b.label((-0.8, 1.0), "1", color="series3")
