"""G6, Chapter 6, fig:rroc-genus-two. A surface of genus 2 over the sphere, with the six Weierstrass points.

Above: the outline of two ellipses with a hole in each, as in fig:divl-opening. The half turn about the dashed axis fixes
six points, the two ends and the two ends of each hole. They are the ramification points of f. Below: the sphere, with
the six branch points on its equator, each under its point. The program checks that there are 2g + 2 = 6 fixed points
with different places, and that the Euler characteristics agree: 2 - 2g = 2 * 2 - 6.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AX, BX, CS = 0.9, 0.55, (-0.725, 0.725)
END = CS[1] + AX
HOLE = 0.4
FIXED = [-END, CS[0] - HOLE, CS[0] + HOLE, CS[1] - HOLE, CS[1] + HOLE, END]
assert len(set(FIXED)) == 6 and 2 - 2 * 2 == 2 * 2 - 6
RX, RY, Y0 = END + 0.35, 0.36, -1.45                 # the sphere is drawn as a flat ellipse

ALT = ("Above, a tinted surface with two holes and a dashed horizontal axis through six dots on it, the two ends of the "
       "surface and the two ends of each hole. Below, a tinted sphere drawn as an ellipse with six dots on its "
       "horizontal axis, each straight under a dot of the surface. An arrow marked f points down.")


def outline():
    top = []
    for x in np.linspace(END, -END, 361):
        top.append((x, max(BX * math.sqrt(max(0.0, 1 - ((x - c) / AX) ** 2)) for c in CS)))
    return top + [(x, -y) for x, y in reversed(top)]


@figure("g6-rroc-genus-two", size=(FULL * 0.9, 2.2), alt=ALT)
def plot(c):
    o = outline()
    c.region(o, color="accent", k=0.88)
    c.path(o, color="ink", width=0.8, closed=True)
    for cx in CS:
        t = np.linspace(math.pi, 2 * math.pi, 60)
        low = [(cx + HOLE * math.cos(s), 0.13 * math.sin(s)) for s in t]
        up = [(x, -y) for x, y in low]
        c.path(low + up[::-1], color="white", width=0.1, closed=True, fill="white")
        c.path(low, color="ink", width=0.8)
        c.path(up, color="ink", width=0.8)
    c.segment((-END - 0.6, 0), (END + 0.6, 0), color="muted", width=0.6, dash="dashed")
    c.label((-END - 0.75, 0.3), "X", pos="center")
    e = [(RX * math.cos(s), Y0 + RY * math.sin(s)) for s in np.linspace(0, 2 * math.pi, 181)[:-1]]
    c.region(e, color="accent", k=0.94)
    c.path(e, color="ink", width=0.8, closed=True)
    c.segment((-RX, Y0), (RX, Y0), color="light", width=0.6)
    c.label((-END - 0.75, Y0 + 0.3), r"\mathbb{P}^1", pos="center")
    for x in FIXED:
        c.segment((x, -0.06), (x, Y0 + 0.06), color="light", width=0.5, dash="dashed")
        c.point((x, 0), r=2.3, color="accent")
        c.point((x, Y0), r=2.0, color="ink")
    x = END + 0.6
    c.arrow((x, -0.35), (x, -1.05), width=0.8)
    c.label((x, -0.7), "f", pos="right", size="footnotesize")
