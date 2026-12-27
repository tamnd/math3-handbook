"""F8 Chapter 7, fig:mtyp-plane. Three kinds of types in two variables, drawn in the real plane.

The program draws the parabola y = x^2 for -2 <= x <= 2, a full dot at (2, 1) for a realized type, and a hollow dot
on the parabola at x = 13/10 for the generic type of the curve. It checks that the hollow dot lies on the parabola,
that the full dot does not, that the samples of the curve satisfy y = x^2, and that the words for the generic type of
the plane, between the two branches, stand away from the curve: each sample is more than 0.5 cm from their box.
The words stand on a white box over the y-axis.
"""

from mhb.figlib import FULL, figure

T0 = 1.3
REAL = (2.0, 1.0)
XS = [-2 + 4 * i / 200 for i in range(201)]
CURVE = [(x, x * x) for x in XS]
BOX = (-0.95, 2.85, 0.95, 3.95)  # the words for the generic type of the plane, in units of the axes

assert abs(T0 * T0 - 1.69) < 1e-12 and REAL[1] != REAL[0] ** 2
assert all(abs(y - x * x) < 1e-12 for x, y in CURVE)


SX, SY = 1.0, 0.62


def dist_box(p, b):
    """The distance in cm on the page from p to the box b, both in units of the axes."""
    dx = max(b[0] - p[0], 0, p[0] - b[2]) * SX
    dy = max(b[1] - p[1], 0, p[1] - b[3]) * SY
    return (dx * dx + dy * dy) ** 0.5


assert all(dist_box((x, y), BOX) > 0.5 for x, y in CURVE if y <= 4.2)

ALT = ("Coordinate axes with the parabola y = x squared. A full dot at (2, 1), off the parabola, stands for a "
       "realized type. A hollow dot on the parabola is labeled (t, t squared), the generic type of the curve. Words "
       "between the two branches name the generic type of the plane, which lies on no curve.")

def P(x, y):
    return (SX * x, SY * y)


@figure("f8-mtyp-plane", size=(FULL * 0.7, 2.6), alt=ALT)
def plane(c):
    c.arrow(P(-2.4, 0), P(2.6, 0), color="ink", width=0.6)
    c.arrow(P(0, -0.5), P(0, 4.4), color="ink", width=0.6)
    c.label(P(2.6, 0), "x", pos="below", size="footnotesize")
    c.label(P(0, 4.4), "y", pos="left", size="footnotesize")
    c.curve([P(x, y) for x, y in CURVE if y <= 4.2], color="accent")
    c.label(P(-2.0, 4.0), r"y = x^2", pos="left", size="footnotesize", gap=3)
    c.point(P(*REAL), label=r"(a, b)", pos="below", r=2.2)
    c.point(P(T0, T0 * T0), label=r"(t, t^2)", pos="right", hollow=True, color="accent", r=2.2, gap=4)
    c.text(P((BOX[0] + BOX[2]) / 2, (BOX[1] + BOX[3]) / 2 + 0.25), "generic type", size="footnotesize", halo=True)
    c.text(P((BOX[0] + BOX[2]) / 2, (BOX[1] + BOX[3]) / 2 - 0.3), "of the plane", size="footnotesize", halo=True)
