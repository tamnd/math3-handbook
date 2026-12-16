"""S24, Chapter 7, fig:plr-kepler (05-plr-conics.md).

Kepler's second law on the orbit r = 0.75 / (1 - 0.5 cos theta) (a = 1, e = 1/2), the Sun S at the pole. The sector
near the perihelion spans pi - 0.6 <= theta <= pi + 0.6; the sector near the aphelion, centred at theta = 0, has the
half-angle chosen so that the two areas (1/2) integral of r^2 d theta are equal.
"""
import math

from mhb.figlib import figure


def R(t):
    return 0.75 / (1 - 0.5 * math.cos(t))


def pt(t):
    return (R(t) * math.cos(t), R(t) * math.sin(t))


def area(t0, t1, n=2000):
    h = (t1 - t0) / n
    return sum(0.5 * R(t0 + (i + 0.5) * h) ** 2 * h for i in range(n))


A1 = area(math.pi - 0.6, math.pi + 0.6)
lo, hi = 0.0, 0.6
for _ in range(60):
    mid = (lo + hi) / 2
    if area(-mid, mid) < A1:
        lo = mid
    else:
        hi = mid
H = lo
assert abs(area(-H, H) - A1) < 1e-9 and H < 0.2

ALT = ("An ellipse with the Sun S at its left focus. Two shaded sectors with their tips at S: a short wide one "
       "reaching to the near end of the ellipse on the left, and a long narrow one reaching to the far end on the "
       "right. The two sectors have the same area.")


def sector(t0, t1, n=60):
    return [(0.0, 0.0)] + [pt(t0 + (t1 - t0) * i / n) for i in range(n + 1)]


@figure("s24-plr-kepler", size=(3.0, 1.9), aspect="equal", alt=ALT)
def kepler(c):
    c.region(sector(math.pi - 0.6, math.pi + 0.6), color="accent", k=0.65, edge="muted", width=0.4)
    c.region(sector(-H, H), color="accent", k=0.65, edge="muted", width=0.4)
    n = 300
    c.curve([pt(2 * math.pi * i / n) for i in range(n + 1)])
    c.point((0, 0), "S", pos="below")
    c.point(pt(math.pi), pos="left", r=1.4)
    c.point(pt(0), pos="right", r=1.4)
