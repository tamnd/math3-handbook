"""F9, Chapter 11, fig:dsdt-analytic. An analytic set is the shadow of a closed set."""

import math

from mhb.figlib import FULL, figure, tint

BLOBS = [(2.7, 2.3, 1.4, 0.8), (6.9, 1.9, 1.1, 1.0)]  # center and half axes of the two parts of F
END, HIGH = 9.0, 3.7
X, Y, OUT = 2.1, 2.55, 4.95


def inside(x, y):
    return any(((x - a) / r) ** 2 + ((y - b) / s) ** 2 <= 1 for a, b, r, s in BLOBS)


assert inside(X, Y) and not any(inside(OUT, HIGH * k / 200) for k in range(201))

ALT = ("Two axes. Above the horizontal axis are two shaded ovals, which together are the closed set F. Two thick "
       "intervals on the horizontal axis below them are the shadow A. A vertical line at the point x goes through a "
       "point of F at the height y. A dashed vertical line at the point x' goes between the ovals and misses F.")


@figure("f9-dsdt-analytic", size=(FULL * 0.8, 2.3), alt=ALT)
def analytic(c):
    c.arrow((0, 0), (END, 0), color="ink", width=0.8)
    c.arrow((0, 0), (0, HIGH), color="ink", width=0.8)
    c.label((END, 0), r"\mathcal{N}", pos="right", size="footnotesize", gap=3)
    c.label((0, HIGH), r"\mathcal{N}", pos="left", size="footnotesize", gap=5)
    for a, b, r, s in BLOBS:
        pts = [(a + r * math.cos(2 * math.pi * k / 90), b + s * math.sin(2 * math.pi * k / 90)) for k in range(90)]
        c.polygon(pts, color="accent", width=1.0, fill=tint("accent", 0.85))
        for z in (a - r, a + r):
            c.segment((z, 0), (z, b), color="light", width=0.6)
        c.segment((a - r, 0), (a + r, 0), color="accent", width=2.6)
    c.label((BLOBS[0][0] + 0.55, BLOBS[0][1]), "F", pos="center", size="footnotesize", color="accent")
    c.label((BLOBS[1][0], BLOBS[1][1]), "F", pos="center", size="footnotesize", color="accent")
    c.segment((X, 0), (X, HIGH), color="ink", width=0.9)
    c.segment((0, Y), (X, Y), color="muted", width=0.7, dash="dotted")
    c.point((X, Y), color="ink", r=2.1)
    c.point((X, 0), color="ink", r=2.1)
    c.label((X, 0), "x", pos="below", size="footnotesize", gap=5)
    c.label((0, Y), "y", pos="left", size="footnotesize", gap=5)
    c.segment((OUT, 0), (OUT, HIGH), color="muted", width=0.9, dash="dashed")
    c.point((OUT, 0), color="muted", r=2.1)
    c.label((OUT, 0), "x'", pos="below", size="footnotesize", gap=5)
    c.label((BLOBS[1][0], 0), "A", pos="below", size="footnotesize", color="accent", gap=5)
    c.label((BLOBS[0][0] + 0.7, 0), "A", pos="below", size="footnotesize", color="accent", gap=5)
