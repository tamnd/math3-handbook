"""T5, Chapter 12, fig:lhmk-opening. The curve 5X^2 + 7Y^2 = 13 and its rational points with a denominator up to 13."""

from math import cos, gcd, pi, sin, sqrt

from mhb.figlib import FULL, figure

BOUND = 13
SOLUTIONS = [(x, y, z) for z in range(1, BOUND + 1) for x in range(2 * z) for y in range(2 * z)
             if 5 * x * x + 7 * y * y == 13 * z * z and gcd(gcd(x, y), z) == 1]
assert SOLUTIONS == [(3, 1, 2), (1, 4, 3), (5, 7, 6), (11, 8, 9), (15, 8, 11), (9, 16, 13)]
A, B = sqrt(13 / 5), sqrt(13 / 7)

ALT = ("An ellipse around the origin with half axes 1.61 and 1.36. Six points in the first quadrant are marked with their "
       "coordinates: (3/2, 1/2), (15/11, 8/11), (11/9, 8/9), (5/6, 7/6), (9/13, 16/13) and (1/3, 4/3). Their mirror "
       "images in the other quadrants are open dots.")


@figure("t5-lhmk-opening", size=(FULL * 0.73, 3.1), aspect="equal", alt=ALT)
def plot(c):
    c.view(-2.05, 2.3, -1.65, 1.85)
    c.arrow((-1.95, 0), (2.05, 0), color="muted", width=0.7)
    c.arrow((0, -1.6), (0, 1.75), color="muted", width=0.7)
    c.label((2.05, 0), "X", pos="right", size="footnotesize", gap=2)
    c.label((0, 1.75), "Y", pos="right", size="footnotesize", gap=3)
    c.polyline([(A * cos(2 * pi * k / 200), B * sin(2 * pi * k / 200)) for k in range(201)], color="accent", width=1.1)
    side = {(9, 16, 13): "below left", (1, 4, 3): "above right", (5, 7, 6): "above right", (11, 8, 9): "above right"}
    for x, y, z in SOLUTIONS:
        for s, t in ((-1, 1), (-1, -1), (1, -1)):
            c.point((s * x / z, t * y / z), color="ink", hollow=True, r=1.7)
        c.point((x / z, y / z), color="ink", r=2.0)
        c.label((x / z, y / z), rf"(\frac{{{x}}}{{{z}}}, \frac{{{y}}}{{{z}}})",
                pos=side.get((x, y, z), "right"), size="footnotesize", gap=3)
    c.label((-A * 0.72, B * 0.72), "5X^2 + 7Y^2 = 13", pos="above left", size="footnotesize", color="accent", gap=1)
