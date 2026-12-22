"""G6, Chapter 8, fig:acrv-opening. A surface of genus 2 and a part of its image in space.

(a) The outline of two ellipses with a hole in each, as in fig:rsurf-genus. (b) The real points (x, x^2, y) of the
image of y^2 = x^5 - 1 under (1 : x : x^2 : y) for 1 <= x <= 2, and their projection to the bottom plane, an arc
of the parabola (x, x^2). The point is drawn at (3 (x - 1), 1.2 (x^2 - 1), y/3). The program checks that the
points satisfy the equation and lie on the cylinder over the parabola.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AX, BX, CS = 0.9, 0.55, (-0.725, 0.725)
END = CS[1] + AX
HOLE = 0.4
TOP, BOTTOM = 2.0, -3.4
YS = np.linspace(-math.sqrt(TOP ** 5 - 1), math.sqrt(TOP ** 5 - 1), 161)
REAL = [((1 + y * y) ** 0.2, (1 + y * y) ** 0.4, y) for y in YS]
assert all(abs(y * y - x ** 5 + 1) < 1e-9 and abs(u - x * x) < 1e-12 for x, u, y in REAL)
assert min(p[0] for p in REAL) == 1.0 and abs(REAL[0][0] - TOP) < 1e-9



def at(x, u, y):
    return (3 * (x - 1), 1.2 * (u - 1), y / 3)


ALT = ("(a) A tinted closed surface with two holes. (b) An accent curve in space, open to the right, of an upper and "
       "a lower half that meet at a marked point. Below it, on a grey horizontal rectangle, is its projection, an "
       "arc of a parabola.")


@figure("g6-acrv-opening", size=(FULL, 2.2), panels=2, share=False, ratios=(1.2, 1), view=(-76, 24), alt=ALT)
def plot(a, b):
    xs = np.linspace(END, -END, 361)
    top = [(x, max(BX * math.sqrt(max(0.0, 1 - ((x - c) / AX) ** 2)) for c in CS)) for x in xs]
    o = top + [(x, -y) for x, y in reversed(top)]
    a.region(o, color="accent", k=0.88)
    a.path(o, color="ink", width=0.8, closed=True)
    for cx in CS:
        t = np.linspace(math.pi, 2 * math.pi, 60)
        low = [(cx + HOLE * math.cos(s), 0.13 * math.sin(s)) for s in t]
        up = [(x, -y) for x, y in low]
        a.path(low + up[::-1], color="white", width=0.1, closed=True, fill="white")
        a.path(low, color="ink", width=0.8)
        a.path(up, color="ink", width=0.8)
    b.polygon3([(-0.5, -0.5, BOTTOM), (3.6, -0.5, BOTTOM), (3.6, 4.1, BOTTOM), (-0.5, 4.1, BOTTOM)], fill="muted",
               k=0.88, opacity=0.6)
    b.path([at(x, u, 0)[:2] + (BOTTOM,) for x, u, y in REAL if y >= 0], color="muted", width=1.1)
    b.path([at(*p) for p in REAL], color="accent", width=1.4)
    b.segment((0, 0, 0), (0, 0, BOTTOM), color="muted", width=0.4, dash="dashed")
    b.point((0, 0, 0), "(1, 1, 0)", pos="left", r=2.0, size="footnotesize")
    b.label(at(*REAL[-1]), "(x, x^2, y)", pos="left", size="footnotesize", gap=5)
    b.label((1.9, 1.9, BOTTOM), "(x, x^2)", pos="below right", size="footnotesize")
