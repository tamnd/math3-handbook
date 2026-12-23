"""G13, Chapter 12, fig:fop-line-points. Three points on a line that meet, and the point of their polynomial."""

from math import isclose

from mhb.figlib import FULL, figure

ROOTS = (-1.5, 0.2, 1.3)                           # the three points at the time t = 1
TIMES = [1.0, 0.75, 0.5, 0.0]
AT, SX, SY = 7.6, 0.85, 0.85                       # the place and the scales of the right picture
assert isclose(sum(ROOTS), 0, abs_tol=1e-12)


def coefficients(rs):
    a, b, d = rs
    return a * b + a * d + b * d, a * b * d


def place(c2, c3):
    return AT + SX * c2, 1.5 + SY * c3


for t in TIMES:
    c2, c3 = coefficients([t * a for a in ROOTS])
    assert all(isclose((t * a) ** 3 + c2 * t * a - c3, 0, abs_tol=1e-12) for a in ROOTS)
    assert 4 * c2**3 + 27 * c3**2 < 0 or t == 0    # three different real points for t > 0
for s in (0.3, 0.9, -0.7):
    c2, c3 = coefficients((s, s, -2 * s))
    assert isclose(4 * c2**3 + 27 * c3**2, 0, abs_tol=1e-12)
ALT = ("Left, a horizontal line for each of four times t. Three points on it move toward each other for smaller t, and for "
       "t = 0 they are one point. Right, a plane with a curve that has a cusp. A second curve inside the cusp leads to "
       "its tip, and it has one marked point for each of the four times.")


@figure("g13-fop-line-points", size=(FULL, 2.4), alt=ALT)
def line_points(c):
    top = 3.0
    for a in ROOTS:
        c.segment((a, top), (0, 0), color="accent", width=0.6, dash="dashed")
    for t in TIMES:
        c.segment((-2.0, top * t), (1.8, top * t), color="ink", width=0.8)
        for a in ROOTS:
            c.point((t * a, top * t), color="accent", r=2.4)
    c.label((-2.0, top), "t = 1", pos="left", gap=5, size="footnotesize")
    c.label((-2.0, 0), "t = 0", pos="left", gap=5, size="footnotesize")
    c.label((1.8, 0), "x", pos="right", gap=5)
    c.segment(place(-3.4, 0), place(1.0, 0), color="muted", width=0.5)
    c.segment(place(0, -1.8), place(0, 1.8), color="muted", width=0.5)
    c.label(place(1.0, 0), "c_2", pos="right", gap=4)
    c.label(place(0, 1.8), "c_3", pos="above", gap=4)
    c.curve([place(*coefficients((s / 100, s / 100, -s / 50))) for s in range(-95, 96)], color="ink", width=1.4)
    c.curve([place(*coefficients([k / 100 * a for a in ROOTS])) for k in range(101)], color="accent", width=1.0,
            dash="dashed")
    for t in TIMES:
        c.point(place(*coefficients([t * a for a in ROOTS])), color="accent", r=2.4)
    c.label(place(*coefficients(ROOTS)), "t = 1", pos="left", gap=5, size="footnotesize", color="accent")
