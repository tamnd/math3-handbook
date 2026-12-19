"""N2, Chapter 6, fig:hder-harmonic.

The graph of the harmonic function u = e^x cos y over the disc of radius 1.5, as a mesh of patches in polar
coordinates, with the boundary curve of the graph in colour and the highest point (1.5, 0, e^1.5) marked.

The method: the program checks that u is harmonic with central differences, and that on a fine polar grid of the
closed disc the largest and the smallest values are taken on the boundary circle, the largest at (1.5, 0).
"""

import math

import numpy as np

from _surf import Mesh
from mhb.figlib import figure

R = 1.5
u = lambda x, y: math.exp(x) * math.cos(y)
d = 1e-3
for x, y in ((0.3, -0.7), (-1.0, 0.4), (0.9, 0.9)):
    lap = (u(x + d, y) + u(x - d, y) + u(x, y + d) + u(x, y - d) - 4 * u(x, y)) / d ** 2
    assert abs(lap) < 1e-4
vals = [(u(r * math.cos(t), r * math.sin(t)), r, t) for r in np.linspace(0, R, 61)
        for t in np.linspace(0, 2 * math.pi, 361)]
top, bottom = max(vals), min(vals)
assert top[1] == R and abs(top[0] - math.exp(R)) < 1e-12 and abs(top[2] % (2 * math.pi)) < 1e-9
assert bottom[1] == R

ALT = ("A curved surface over a disc. It is low and nearly flat on the left side and rises steeply to the right, "
       "where the highest point sits on the rim of the disc. The rim of the surface is drawn in colour; the "
       "surface has no peak and no pit inside the rim.")

NR, NT = 6, 24


@figure("n2-harmonic", size=(3.2, 2.7), view=(-60, 20), alt=ALT)
def harmonic(c):
    mesh = Mesh(c)
    mesh.axes((2.0, 2.0, 5.0), labels=("x", "", "z"))
    c.label((0, 2.0, 0), "y", pos=-110, color="muted", gap=8)
    rs = np.linspace(0, R, NR + 1)
    ts = np.linspace(0, 2 * math.pi, NT + 1)
    for i in range(NR):
        for j in range(NT):
            cell = [(rs[i], ts[j]), (rs[i + 1], ts[j]), (rs[i + 1], ts[j + 1]), (rs[i], ts[j + 1])]
            pts = [(r * math.cos(t), r * math.sin(t)) for r, t in cell]
            mesh.cell([(x, y, u(x, y)) for x, y in pts], fill="accent", k=0.5, opacity=0.85, width=0.3)
    tt = np.linspace(0, 2 * math.pi, 97)
    rim = [(R * math.cos(t), R * math.sin(t)) for t in tt]
    mesh.polyline([(*p, u(*p)) for p in rim], color="accent", width=1.2, bias=0.2)
    mesh.polyline([(*p, 0) for p in rim], color="light", width=0.4)
    mesh.draw()
    c.point((R, 0, math.exp(R)), r"e^{1.5}", pos="right")
