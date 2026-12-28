"""G14, Chapter 4, fig:sfin-chow. Chow's lemma: a projective scheme Z' over Y maps onto the proper scheme Z."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

ALT = ("An upper oval Z' and a lower oval Z, with an arrow pi down from Z' to Z. In Z a short thick curve is marked B. "
       "In Z' a larger tinted patch above it is marked pi^{-1}(B). The parts outside these sets are marked with the "
       "same letter U. From Z' and from Z arrows go right to Y: the upper one is marked projective, the lower proper.")


def oval(o, a, b, n=72):
    return [(o[0] + a * cos(2 * pi * i / n), o[1] + b * sin(2 * pi * i / n)) for i in range(n)]


TOP, LOW, PATCH = oval((0, 2.6), 2.6, 0.85), oval((0, 0), 2.6, 0.75), oval((0.9, 2.6), 0.75, 0.5)
CURVE = [(0.5 + 0.8 * i / 20, 0.12 * sin(2 * pi * i / 20)) for i in range(21)]
assert all((x / 2.6) ** 2 + ((y - 2.6) / 0.85) ** 2 < 0.8 for x, y in PATCH)
assert all((x / 2.6) ** 2 + (y / 0.75) ** 2 < 0.5 for x, y in CURVE)


@figure("g14-sfin-chow", size=(FULL, 2.3), alt=ALT)
def chow(c):
    c.region(TOP, color="muted", k=0.9, edge="ink", width=0.8)
    c.region(LOW, color="muted", k=0.9, edge="ink", width=0.8)
    c.region(PATCH, color="accent", k=0.8, edge="accent", width=1.0)
    c.polyline(CURVE, color="accent", width=2.0)
    c.label((-2.75, 2.6), "Z'", pos="left")
    c.label((-2.75, 0), "Z", pos="left")
    c.label((-1.2, 2.6), "U", pos="center")
    c.label((-1.2, 0), "U", pos="center")
    c.label((0.9, 2.6), r"\pi^{-1}(B)", pos="center", size="small", color="accent")
    c.label((1.45, 0.02), "B", pos="right", size="small", color="accent")
    c.arrow((0, 1.65), (0, 0.85), width=1.1)
    c.label((0.05, 1.25), r"\pi", pos="right")
    y = (8.4, 1.3)
    c.label(y, "Y", pos="center")
    c.arrow((2.8, 2.5), (y[0] - 0.4, 1.45), width=1.1)
    c.arrow((2.8, 0.05), (y[0] - 0.4, 1.15), width=1.1)
    c.text((5.6, 2.25), "projective", pos="above", size="small")
    c.text((5.6, 0.35), "proper", pos="below", size="small")
