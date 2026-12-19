"""S24, Chapter 4, fig:con-curves (01-con-slices.md).

The four cuts of fig:con-opening, drawn in their own planes. In the plane with the tilt t through (0, 0, 1), with u
measured along the plane and v across it, the cone x^2 + y^2 = k^2 z^2 (k = tan 30 degrees) gives
v^2 = (k^2 sin^2 t - cos^2 t) u^2 + 2 k^2 sin t u + k^2. The coefficient of u^2 is negative for t = 0 and 40 degrees
(circle, ellipse), 0 for t = 60 degrees (parabola) and positive for t = 80 degrees (hyperbola).
"""
import math

from mhb.figlib import WIDE, figure

K2 = math.tan(math.radians(30)) ** 2


def coeffs(deg):
    t = math.radians(deg)
    return K2 * math.sin(t) ** 2 - math.cos(t) ** 2, 2 * K2 * math.sin(t), K2


assert coeffs(0)[0] < 0 and coeffs(40)[0] < 0 and abs(coeffs(60)[0]) < 1e-12 and coeffs(80)[0] > 0

ALT = ("Four panels with u and v axes. Panel a: a circle of radius about 0.58 about the origin. Panel b: an ellipse, "
       "longer along u, from about u = -0.51 to u = 1.46. Panel c: a parabola that opens toward positive u, with its "
       "vertex at about u = -0.58. Panel d: a hyperbola with two branches, one opening to the right from about "
       "u = -0.78 and one opening to the left from about u = -1.46.")


def closed(A, B, C, n=120):
    u0 = -B / (2 * A)
    q0 = A * u0 * u0 + B * u0 + C
    su, sv = math.sqrt(q0 / -A), math.sqrt(q0)
    return [(u0 + su * math.cos(2 * math.pi * i / n), sv * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]


@figure("s24-con-curves", size=(WIDE, 2.0), panels=4, share=False, aspect="equal", alt=ALT)
def curves(a, b, c, d):
    for cv, deg, name, x1 in ((a, 0, "circle", 1.0), (b, 40, "ellipse", 1.8)):
        A, B, C = coeffs(deg)
        cv.axes(-1.0, x1, -1.0, 1.0, xticks=(), yticks=(), xlabel="u", ylabel="v", zero="" if deg else "0")
        if deg:   # the ellipse passes below left of the origin, so the 0 goes inside it
            cv.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
        cv.curve(closed(A, B, C))
        cv.caption = name
    A, B, C = coeffs(60)
    c.axes(-1.0, 1.6, -1.3, 1.3, xticks=(), yticks=(), xlabel="u", ylabel="v", zero="")
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)   # inside the parabola
    c.curve([((v * v - C) / B, v) for v in [-1.2 + 2.4 * i / 120 for i in range(121)]])
    c.caption = "parabola"
    A, B, C = coeffs(80)
    vs = [-1.0 + 2.0 * i / 120 for i in range(121)]
    d.axes(-3.2, 1.0, -1.1, 1.1, xticks=(), yticks=(), xlabel="u", ylabel="v", zero="")
    d.label((0, 0), "0", pos=-30, size="footnotesize", gap=2.6)   # inside the right branch
    for s in (1, -1):
        d.curve([((-B + s * math.sqrt(B * B - 4 * A * (C - v * v))) / (2 * A), v) for v in vs])
    d.caption = "hyperbola"
