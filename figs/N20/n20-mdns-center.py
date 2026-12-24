"""N20, Chapter 5, fig:mdns-center. The center of mass of a one-sided measure, and the two balls of the proof with their shells.

(a) Two rays above a line, with the length as the measure. The program checks b(r) = r(d1 + d2)/4 against a sum. (b) The balls with
radius 1 around 0 and y, |y| = 0.34. The program checks on a grid that the shells lie outside the two balls of radius 1 - |y|.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

D = [(math.cos(a), math.sin(a)) for a in (math.radians(28), math.radians(118))]
B = np.array([(D[0][i] + D[1][i]) / 4 for i in (0, 1)])
ts = (np.arange(4000) + 0.5) / 4000
assert np.allclose(sum(np.array(d) * ts.sum() / 4000 for d in D) / 2, B) and B[1] > 0
H = 0.34
g = np.linspace(-1.5, 1.8, 331)
X, Y = np.meshgrid(g, g)
r0, r1 = np.hypot(X, Y), np.hypot(X - H, Y)
shell = (r0 <= 1) ^ (r1 <= 1)
assert not (shell & (np.minimum(r0, r1) <= 1 - H - 1e-9)).any() and shell.any()
A0 = math.acos(H / 2)     # the circles around 0 and y meet at the angles A0 and -A0


def arc(cx, a, b, n=70):
    return [(cx + math.cos(t), math.sin(t)) for t in np.linspace(a, b, n)]


LEFT = arc(0, A0, 2 * math.pi - A0) + arc(H, math.pi + A0, math.pi - A0)
RIGHT = arc(H, -(math.pi - A0), math.pi - A0) + arc(0, A0, -A0)
for pts in (LEFT, RIGHT):
    assert all(min(math.hypot(x, y), math.hypot(x - H, y)) <= 1 + 1e-9 for x, y in pts)
ALT = ("Two panels. (a) Two rays start at a point 0 on a horizontal line and go up. A circle of radius r is drawn around 0. An arrow "
       "from 0 to the center of mass b(r) points into the upper half. (b) Two large circles of the same size around 0 and y. The two "
       "crescents between them are shaded. Two smaller dashed circles around 0 and y lie outside the "
       "crescents, and each touches one of them at one point.")


@figure("n20-mdns-center", size=(FULL * 0.9, 2.25), panels=2, share=False, ratios=[1, 1], alt=ALT)
def draw(one, two):
    one.region([(-1.45, 0), (1.45, 0), (1.45, -0.42), (-1.45, -0.42)], color="light", k=0.6)
    one.segment((-1.45, 0), (1.45, 0), color="ink", width=0.8)
    one.circle((0, 0), 1, color="muted", width=0.7)
    for d in D:
        one.segment((0, 0), (1.32 * d[0], 1.32 * d[1]), color="series1", width=1.5)
    one.arrow((0, 0), B, color="ink", width=1.1)
    one.label(B, "b(r)", pos="above", gap=3)
    one.point((0, 0), r=1.9)
    one.label((0, 0), "0", pos="below", gap=4)
    one.label((math.cos(math.radians(155)), math.sin(math.radians(155))), "r", pos="left", gap=4)
    one.label((1.3 * D[1][0], 1.3 * D[1][1]), r"\operatorname{supp}\nu", pos="right", color="series1", gap=5)
    two.region(LEFT, color="series1", k=0.72)
    two.region(RIGHT, color="series2", k=0.72)
    two.circle((0, 0), 1, color="series1", width=1.0)
    two.circle((H, 0), 1, color="series2", width=1.0)
    two.circle((0, 0), 1 - H, color="series1", width=0.6, dash="dashed")
    two.circle((H, 0), 1 - H, color="series2", width=0.6, dash="dashed")
    two.point((0, 0), r=1.7)
    two.point((H, 0), r=1.7)
    two.label((0, 0), "0", pos="below", gap=3)
    two.label((H, 0), "y", pos="below", gap=3)
    two.label((math.cos(2.5), math.sin(2.5)), "B", pos="above left", color="series1", gap=2)
    two.label((H + math.cos(0.64), math.sin(0.64)), "B'", pos="above right", color="series2", gap=2)
