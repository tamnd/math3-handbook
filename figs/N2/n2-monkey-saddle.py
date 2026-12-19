"""N2, Chapter 7, fig:ext-monkey-saddle.

The monkey saddle f(x, y) = x^3 - 3xy^2 = r^3 cos 3 theta. Panel (a) shows its graph over the unit disc, as a mesh
in polar coordinates. Panel (b) shows the three lines through the origin where f = 0, at the angles 30, 90 and 150
degrees, and the six sectors between them, where f is alternately positive and negative.

The method: the program checks the polar form r^3 cos 3 theta at a few points, checks that the gradient and the
Hessian matrix vanish at the origin, and checks the sign of f in the middle of each sector.
"""

import math

import numpy as np

from _surf import Mesh
from mhb.figlib import FULL, figure

f = lambda x, y: x ** 3 - 3 * x * y * y
for r, t in ((0.5, 0.3), (0.9, 2.0), (0.7, -1.1)):
    assert abs(f(r * math.cos(t), r * math.sin(t)) - r ** 3 * math.cos(3 * t)) < 1e-12
d = 1e-4
assert abs(f(d, 0) - f(-d, 0)) / (2 * d) < 1e-7 and abs(f(0, d) - f(0, -d)) / (2 * d) < 1e-7
assert abs(f(d, 0) - 2 * f(0, 0) + f(-d, 0)) / d ** 2 < 1e-3
for k in range(6):
    t = k * math.pi / 3
    assert (f(math.cos(t), math.sin(t)) > 0) == (k % 2 == 0)

ALT = ("Left: a surface over a disc with three valleys and three ridges that meet at a flat centre, like a saddle "
       "with places for two legs and a tail. Right: three lines through the origin divide the disc into six equal "
       "sectors, marked plus and minus in turn; the sector around the positive x-axis is plus.")

NR, NT = 6, 36


@figure("n2-monkey-saddle", size=(FULL, 2.3), panels=2, view=(30, 28), share=False, alt=ALT)
def monkey_saddle(a, b):
    mesh = Mesh(a)
    mesh.axes((1.4, 1.4, 1.1))
    rs = np.linspace(0, 1, NR + 1)
    for i in range(NR):
        m = NT // 3 if i == 0 else NT
        ts = np.linspace(0, 2 * math.pi, m + 1)
        for j in range(m):
            cell = [(rs[i], ts[j]), (rs[i + 1], ts[j]), (rs[i + 1], ts[j + 1]), (rs[i], ts[j + 1])]
            pts = [(r * math.cos(t), r * math.sin(t)) for r, t in cell]
            mesh.cell([(x, y, f(x, y)) for x, y in pts], fill="accent", k=0.5, opacity=0.9, width=0.25)
    mesh.draw()
    a.point((0, 0, 0))
    a.caption = "the graph over the unit disc"
    b.camera = None
    b.view(-1.25, 1.25, -1.2, 1.2)
    for k in range(6):
        t0, t1 = math.pi / 6 + k * math.pi / 3, math.pi / 6 + (k + 1) * math.pi / 3
        arc = [(math.cos(t), math.sin(t)) for t in np.linspace(t0, t1, 20)]
        if k % 2 == 1:
            b.region([(0, 0)] + arc, color="accent", k=0.25)
        tm = (t0 + t1) / 2
        b.label((0.62 * math.cos(tm), 0.62 * math.sin(tm)), "-" if k % 2 == 0 else "+", pos="center")
    b.circle((0, 0), 1, color="muted", width=0.5)
    for k in range(3):
        t = math.pi / 6 + k * math.pi / 3
        b.segment((-math.cos(t), -math.sin(t)), (math.cos(t), math.sin(t)), color="ink", width=0.8)
    b.point((0, 0))
    b.caption = "the signs of $f$"
