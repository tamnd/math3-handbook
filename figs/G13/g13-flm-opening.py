"""G13, Chapter 11, fig:flm-opening. The curves xy = t, and some fibres of the blow-up of the plane at the origin."""

from math import cos, isclose, pi, sin

from mhb.figlib import FULL, figure

R = 2.0
TS = [0.25, 0.8, 1.6]
AT, UP, RAD = 6.6, 2.05, 0.55                      # the place of the right picture, and the height and radius of the circle


def page(x, y, z):
    """An oblique picture of space: the plane z = 0 is seen from above."""
    return AT + x + 0.45 * y, -1.45 + 0.42 * y + z


def fibre(angle):
    """The point of the circle that belongs to the line with this angle; the angles a and a + pi give the same point."""
    return RAD * cos(2 * angle), UP + RAD * sin(2 * angle)


DOTS = [(r, a) for a in (0.1, 1.2, 2.5) for r in (-1.45, 1.45)]
for _, a in DOTS:
    assert all(isclose(p, q, abs_tol=1e-12) for p, q in zip(fibre(a), fibre(a + pi), strict=True))
for t in TS:
    assert all(isclose((t / y) * y, t) for y in (0.5, 1.0, 2.0))
ALT = ("Left, three curves xy = t with t positive and, heavier, the two axes for t = 0. Right, a plane with the origin and six other "
       "points. Over each of the six points there is one point. Over the origin there is a whole circle.")


@figure("g13-flm-opening", size=(FULL, 2.5), alt=ALT)
def opening(c):
    for t in TS:
        n = 40
        xs = [t / R * (R * R / t) ** (i / n) for i in range(n + 1)]
        for s in (1, -1):
            c.curve([(s * x, s * t / x) for x in xs], color="accent", width=1.0)
    c.segment((-R, 0), (R, 0), color="ink", width=1.8)
    c.segment((0, -R), (0, R), color="ink", width=1.8)
    c.label((R, 0), "t = 0", pos="right", gap=4, size="footnotesize")
    c.label((R, TS[1] / R), "xy = t", pos="right", gap=4, size="footnotesize", color="accent")
    square = [page(x, y, 0) for x, y in ((-1.8, -1.6), (1.8, -1.6), (1.8, 1.6), (-1.8, 1.6))]
    c.region(square, color="muted", k=0.88, edge="muted", width=0.6)
    for r, a in DOTS:
        x, y = r * cos(a), r * sin(a)
        low, high = page(x, y, 0), page(x, y, fibre(a)[1])
        c.segment(low, high, color="muted", width=0.5, dash="dashed")
        c.point(low, color="ink")
        c.point(high, color="accent", r=2.2)
    o = page(0, 0, 0)
    c.segment(o, (o[0], o[1] + UP - RAD), color="muted", width=0.5, dash="dashed")
    c.circle((o[0], o[1] + UP), RAD, color="accent", width=1.6)
    c.point(o, color="ink", r=2.4)
    c.label(o, "0", pos="below", gap=4, size="footnotesize")
    c.label((o[0], o[1] + UP + RAD), r"\mathbb{P}^1", pos="above", gap=4, color="accent")
    c.label(page(1.8, 0.5, 0), r"\mathbb{A}^2", pos="right", gap=6)
