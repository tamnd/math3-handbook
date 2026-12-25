"""G6, Chapter 8, fig:acrv-canonical-hyperelliptic. The canonical map of a hyperelliptic surface of genus 3.

Above, the real points of y^2 = h(x) with h(x) = -(x^2 - 1)(x^2 - 4)(x^2 - 9)(x^2 - 16), four ovals over the intervals
[-4, -3], [-2, -1], [1, 2] and [3, 4]. The height drawn is y/75. Below, the conic (x, x^2), drawn as x^2/9 and moved
down. The program checks the sign of h between the roots, the genus 8/2 - 1 = 3, and that the two points over x = 3.5
have the same image.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

OVALS = [(-4, -3), (-2, -1), (1, 2), (3, 4)]


def h(x):
    return -(x * x - 1) * (x * x - 4) * (x * x - 9) * (x * x - 16)


ROOTS = sorted(r for o in OVALS for r in o)
assert len(set(ROOTS)) == 8 and all(h(r) == 0 for r in ROOTS) and 8 // 2 - 1 == 3
assert all(h((u + v) / 2) > 0 for u, v in OVALS)
assert all(h(x) < 0 for x in (-5, -2.5, 0, 2.5, 5))
X0 = 3.5


def conic(x):
    return (x, x * x / 9 - 3.6)


ALT = ("Above, a horizontal axis with four closed accent ovals, symmetric about the middle. The two outer ones are "
       "taller. Below, a parabola with four thick accent arcs, one under each oval. A dashed vertical line goes from "
       "two points of the right oval, one above the other, to one point of the parabola.")


@figure("g6-acrv-canonical-hyperelliptic", size=(FULL * 0.8, 2.9), alt=ALT)
def plot(c):
    c.segment((-4.7, 0), (4.7, 0), color="muted", width=0.6)
    c.label((4.7, 0), "x", pos="right", size="footnotesize")
    for u, v in OVALS:
        t = np.linspace(0, 2 * math.pi, 121)
        pts = [((u + v) / 2 + (v - u) / 2 * math.cos(s), s) for s in t]
        c.path([(x, math.copysign(math.sqrt(max(0.0, h(x))) / 75, math.sin(s))) for x, s in pts], color="accent",
               width=1.4, closed=True)
        c.path([conic(x) for x in np.linspace(u, v, 41)], color="accent", width=3.0)
    c.path([conic(x) for x in np.linspace(-4.5, 4.5, 121)], color="ink", width=0.7)
    y0 = math.sqrt(h(X0)) / 75
    c.segment((X0, y0), conic(X0), color="muted", width=0.6, dash="dashed")
    c.point((X0, y0), r=2.0)
    c.point((X0, -y0), r=2.0)
    c.point(conic(X0), r=2.0)
    c.arrow((0, -0.7), (0, -2.5), color="ink", width=0.7)
    c.label((0, -1.6), r"\varphi_K", pos="right", size="footnotesize")
    c.label(conic(0), "(1 : x : x^2)", pos="below", size="footnotesize", gap=5)
