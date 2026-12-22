"""G8, Chapter 5, fig:jac-cpn.

Spheres of radius r in CP^2. (a) The lengths |sin 2r|/2 and sin r of the Jacobi fields with J(0) = 0 and the derivatives iw and u at 0,
for 0 <= r <= pi. (b) For r = pi/8, pi/4, 3 pi/8, pi/2 the ellipse with the half axes sin r (across, direction u) and sin(2r)/2 (up,
direction iw).

The program takes z = e1, w = e2, u = e3 in C^3, differentiates the families of unitary maps, removes the part along the fibre and
checks both lengths at twelve values of r.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def length(r, kind):
    """The length of the horizontal part of d/ds of the family at the point cos r z + sin r w."""
    def f(s):
        w = np.array([0, np.exp(1j * s), 0]) if kind == "iw" else np.array([0, math.cos(s), math.sin(s)], complex)
        return math.cos(r) * np.array([1, 0, 0], complex) + math.sin(r) * w
    h = 1e-5
    d, c = (f(h) - f(-h)) / (2 * h), f(0)
    fibre = 1j * c
    return np.linalg.norm(d - np.vdot(fibre, d).real * fibre)


for r in np.linspace(0.1, 3.0, 12):
    assert abs(length(r, "iw") - abs(math.sin(2 * r)) / 2) < 1e-9 and abs(length(r, "u") - math.sin(r)) < 1e-9
ALT = ("On the left two curves over the radius from 0 to pi: a high arc that ends at pi, and two arcs of half the height with a zero at pi/2. "
       "On the right four shapes: a small round ellipse, a larger one that is wider than high, a flat one, and a segment.")


@figure("g8-jac-cpn", size=(FULL, 2.3), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def picture(a, b):
    p = Plot(a, (0, 1.05 * math.pi), (0, 1.15), xlabel="r", xticks=[(math.pi / 2, r"\tfrac{\pi}{2}"), (math.pi, r"\pi")],
             yticks=[(0.5, r"\tfrac{1}{2}"), (1, "1")], H=2.0)
    p.f(math.sin, 0, math.pi, color="ink", width=1.2)
    p.f(lambda r: abs(math.sin(2 * r)) / 2, 0, math.pi / 2, color="accent", width=1.4)
    p.f(lambda r: abs(math.sin(2 * r)) / 2, math.pi / 2, math.pi, color="accent", width=1.4)
    p.label((2.2, math.sin(2.2)), r"u", pos="above right")
    p.label((math.pi / 4, 0.5), r"iw", pos="below", gap=4)
    for k, (x, y) in zip((1, 2, 3, 4), ((-1.15, 0.65), (1.05, 0.65), (-1.15, -0.85), (1.05, -0.85))):
        r = k * math.pi / 8
        ts = np.linspace(0, 2 * math.pi, 73)[:-1]
        pts = [(x + math.sin(r) * math.cos(t), y + math.sin(2 * r) / 2 * math.sin(t)) for t in ts]
        if k < 4:
            b.path(pts, color="accent", width=1.2, closed=True, fill=tint("accent", 0.8))
        else:
            b.path([(x - 1, y), (x + 1, y)], color="accent", width=1.6)
        b.point((x, y), r=1.2)
        name = {1: r"r = \tfrac{\pi}{8}", 2: r"r = \tfrac{\pi}{4}", 3: r"r = \tfrac{3\pi}{8}", 4: r"r = \tfrac{\pi}{2}"}[k]
        b.label((x, y - 0.52), name, pos="below", size="footnotesize", gap=2)
