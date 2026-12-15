"""S19, Chapter 6, fig:rad-opening (index.md).

A pendulum of length 1 m swings 20 degrees to each side of the vertical. The bob moves along an arc of the circle with
radius 1 about the pivot. The arc for 20 degrees has the length 20/360 of the circumference 2*pi, that is pi/9 m.
"""
import math

from mhb.figlib import figure

L = 1.0
a = 20.0
s = a / 360 * 2 * math.pi * L
assert abs(s - math.pi / 9) < 1e-12 and abs(s - 0.349) < 1e-3


def bob(deg):
    t = math.radians(-90 + deg)
    return (L * math.cos(t), L * math.sin(t))


@figure("s19-rad-opening", size=(2.6, 2.0), alt="A pendulum hangs from a pivot at the top. The string has the length 1 m. The bob swings 20 degrees to the right of the vertical. The path of the bob is an arc of a circle with the centre at the pivot, marked s.")
def opening(k):
    o = (0.0, 0.0)
    k.segment((-0.35, 0), (0.35, 0), color="ink", width=1.2)
    k.segment(o, (0, -L), color="muted", dash="dashed")
    k.segment(o, bob(a), color="ink", width=1.0)
    k.arc(o, L, -90 - a, -90 + a, color="muted", dash="dotted")
    k.arc(o, L, -90, -90 + a, color="accent", width=1.6)
    k.angle(o, (0, -L), bob(a), r=28, color="ink")
    k.label((0.1, -0.42), "20^\\circ", size="footnotesize")
    k.point(bob(a), color="ink", r=3.2)
    k.point((0, -L), color="muted", r=3.2, hollow=True)
    m = bob(a / 2)
    k.label((m[0], m[1] - 0.02), "s", pos="below", color="accent")
    k.label((0.5 * bob(a)[0] + 0.03, 0.5 * bob(a)[1]), "1\\ \\mathrm{m}", pos="right", size="footnotesize")
