"""A5, Chapter 7, fig:cycl-17-gon. The regular 17-gon from four quadratic equations.

A point (x, 0) lies on the circle with diameter from (0, 1) to (s, c) exactly when x(x - s) + (0 - 1)(0 - c) = 0,
that is x^2 - sx + c = 0 (Carlyle's circle). Left: four such circles solve the quadratics of prop:cycl-periods-17:
x^2 + x - 4 for eta_0, eta_1 (s = -1, c = -4); x^2 - eta_0 x - 1 for xi_0, xi_2; x^2 - eta_1 x - 1 for xi_1,
xi_3; and x^2 - xi_0 x + xi_1 for lambda_0, lambda_4. Right: the line x = lambda_0/2 = cos(2 pi/17) meets the unit
circle at zeta, and the 17-gon follows. The program computes the periods from the roots of unity and checks that
the axis points of each circle are the roots of its quadratic.
"""

import cmath
import math

from mhb.figlib import figure, tint

P = 17
Z = [cmath.exp(2j * math.pi * a / P) for a in range(P)]


def per(exps):
    v = sum(Z[a] for a in exps)
    assert abs(v.imag) < 1e-12
    return v.real


ETA0, ETA1 = per([1, 2, 4, 8, 9, 13, 15, 16]), per([3, 5, 6, 7, 10, 11, 12, 14])
XI0, XI1, XI2, XI3 = per([1, 4, 13, 16]), per([3, 5, 12, 14]), per([2, 8, 9, 15]), per([6, 7, 10, 11])
LAM0, LAM4 = per([1, 16]), per([4, 13])


def roots(s, c):
    d = math.sqrt(s * s - 4 * c)
    return (s + d) / 2, (s - d) / 2


CIRCLES = [  # (s, c, the two roots, colour)
    (-1.0, -4.0, (ETA0, ETA1), "muted"),
    (ETA0, -1.0, (XI0, XI2), "ink"),
    (ETA1, -1.0, (XI1, XI3), "ink"),
    (XI0, XI1, (LAM0, LAM4), "accent"),
]
for s, c, want, _ in CIRCLES:
    got = roots(s, c)
    assert abs(got[0] - want[0]) < 1e-12 and abs(got[1] - want[1]) < 1e-12
assert abs(LAM0 / 2 - math.cos(2 * math.pi / 17)) < 1e-12

ALT = ("Left: a horizontal axis with four circles. Each circle has a diameter from the point (0, 1) to a point "
       "(s, c), and crosses the axis at the two roots of x squared minus s x plus c. The first, large and grey, "
       "crosses at eta 0, about 1.56, and eta 1, about minus 2.56. Two black circles cross at xi 0, about 2.05, "
       "and at xi 1, about 0.34, with their partners. A small red circle crosses at lambda 0, about 1.86. Right: a "
       "unit circle with a regular 17-gon inscribed in red. A dashed vertical line at x = lambda 0 over 2 meets the "
       "circle at the first corner zeta.")


@figure("a5-cycl-17-gon", size=(5.1, 3.1), panels=2, share=False, ratios=(1.45, 1), alt=ALT)
def gon(a, b):
    a.segment((-3.3, 0), (2.5, 0), color="muted", width=0.4)
    a.segment((0, -4.3), (0, 1.9), color="muted", width=0.4)
    a.point((0, 1), color="ink", r=1.4)
    for s, c, (r1, r2), col in CIRCLES:
        cx, cy = s / 2, (1 + c) / 2
        rad = math.hypot(s / 2, (1 - c) / 2)
        a.circle((cx, cy), rad, color=col, width=0.6 if col != "accent" else 0.9)
        a.segment((0, 1), (s, c), color=col, width=0.35, dash="dashed")
        a.point((s, c), color=col, r=1.4)
    # eta_0 and xi_1 sit inside the red circle: eta_0 is labelled below the arc, xi_1 above the axis inside it.
    marks = [(ETA0, r"\eta_0", -90, "muted", 13.5), (ETA1, r"\eta_1", -60, "muted", 2.2),
             (XI0, r"\xi_0", -45, "ink", 2.2), (XI1, r"\xi_1", 40, "ink", 3.0),
             (LAM0, r"\lambda_0", 115, "accent", 2.2)]
    for x, name, ang, col, gap in marks:
        a.point((x, 0), color=col)
        a.label((x, 0), name, pos=ang, color=col, size="scriptsize", halo=True, gap=gap)
    a.view(-3.4, 2.6, -4.35, 1.95)

    b.circle((0, 0), 1.0, color="muted", width=0.5)
    b.segment((-1.2, 0), (1.25, 0), color="muted", width=0.4)
    pts = [(Z[k].real, Z[k].imag) for k in range(P)]
    b.polygon(pts, color="accent", width=0.8)
    x = LAM0 / 2
    b.segment((x, -1.1), (x, 1.1), color="ink", width=0.5, dash="dashed")
    b.point((x, 0))
    b.label((x, 0), r"\lambda_0/2", pos="below left", size="scriptsize", halo=True)
    b.point(pts[1], r"\zeta", pos="above right", color="accent", size="scriptsize")
    b.point(pts[0], "1", pos="above right", size="scriptsize")   # above right, off the real axis
    b.view(-1.25, 1.3, -1.3, 1.3)
