"""T8, Chapter 10, fig:dsun-pell. The hyperbola x^2 - 2y^2 = 1 and the cubic curve of the chapter on the same scale.

The program lists the lattice points with |x| <= 17 on both curves: 10 on the hyperbola and nine on the cubic.
"""

import math

from mhb.figlib import figure

XM, YM = 17.6, 12.6


def form(x, y):
    return x**3 + x * x * y - 2 * x * y * y - y**3


R = range(-17, 18)
PELL = [(x, y) for x in R for y in R if x * x - 2 * y * y == 1]
assert sorted(PELL) == sorted({(s * x, t * y) for x, y in ((1, 0), (3, 2), (17, 12)) for s in (1, -1) for t in (1, -1)})
NINE = [(x, y) for x in R for y in R if form(x, y) == 1]
assert len(NINE) == 9
ROOTS = [2 * math.cos(2 * math.pi * k / 7) for k in (1, 2, 3)]


def branches():
    """In the direction phi the cubic curve has the radius form(cos phi, sin phi)^(-1/3)."""
    cuts = sorted((math.atan2(s, s * t)) % (2 * math.pi) for t in ROOTS for s in (1, -1))
    cuts.append(cuts[0] + 2 * math.pi)
    for a, b in zip(cuts, cuts[1:]):
        m = (a + b) / 2
        if form(math.cos(m), math.sin(m)) <= 0:
            continue
        pts = []
        for k in range(1, 6000):
            phi = a + (b - a) * (1 - math.cos(math.pi * k / 6000)) / 2
            r = form(math.cos(phi), math.sin(phi)) ** (-1 / 3)
            p = (r * math.cos(phi), r * math.sin(phi))
            if abs(p[0]) <= XM and abs(p[1]) <= YM and (not pts or math.dist(p, pts[-1]) > 0.12):
                pts.append(p)
        yield pts


ALT = ("Two pictures side by side on the same scale. On the left the two branches of a hyperbola with ten lattice points, which "
       "go on for ever: (1, 0), (3, 2), (17, 12) and their mirror images. On the right a cubic curve with three branches and nine "
       "lattice points, all near the center.")
SHIFT = 40.0


@figure("t8-dsun-pell", size=(5.3, 2.1), aspect="equal", alt=ALT)
def plot(c):
    c.view(-18.6, SHIFT + 18.6, -15.8, 13.6)
    for x in (0, SHIFT):
        c.segment((x - XM, 0), (x + XM, 0), color="muted", width=0.5)
        c.segment((x, -YM), (x, YM), color="muted", width=0.5)
    t1 = math.acosh(XM)
    for s in (1, -1):
        c.path([(s * math.cosh(t1 * k / 60), math.sinh(t1 * k / 60) / math.sqrt(2)) for k in range(-60, 61)], color="series1", width=1.0)
    for p in PELL:
        c.point(p, color="series2", r=1.8)
    c.label((3, 2), "(3, 2)", pos="below right", size="footnotesize")
    c.label((17, 12), "(17, 12)", pos="left", size="footnotesize", gap=5)
    for pts in branches():
        c.path([(SHIFT + x, y) for x, y in pts], color="series1", width=1.0)
    for x, y in NINE:
        c.point((SHIFT + x, y), color="series2", r=1.8)
    c.label((SHIFT + 5, 4), "(5, 4)", pos="below right", size="footnotesize")
    c.label((0, -14.4), "x^2 - 2y^2 = 1", pos="center", size="footnotesize")
    c.label((SHIFT, -14.4), "x^3 + x^2y - 2xy^2 - y^3 = 1", pos="center", size="footnotesize")
