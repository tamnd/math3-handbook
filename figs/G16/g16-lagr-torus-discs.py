"""G16, Chapter 4, fig:lagr-torus-discs. The discs of the torus T(1, 2) in the two coordinate planes.

Two circles at the same scale with the radii sqrt(1 / pi) and sqrt(2 / pi), and the tangent line at eight points. The
program asserts the areas and that the square of the unit tangent vector turns twice around the unit circle.
"""

import math

import numpy as np

from mhb.figlib import figure, style

RADII = [math.sqrt(1 / math.pi), math.sqrt(2 / math.pi)]
TAU = 2 * math.pi

for r, area in zip(RADII, (1, 2)):
    assert math.isclose(math.pi * r * r, area)
    z = r * np.exp(1j * np.linspace(0, TAU, 721))
    d = np.diff(z)
    rho = (d / np.abs(d)) ** 2
    turns = np.sum(np.angle(np.roll(rho, -1) / rho)) / TAU
    assert math.isclose(turns, 2, abs_tol=1e-9)

ALT = ("Two shaded discs, and the right one is larger. The left disc has the number 1 and the right disc has the "
       "number 2 near the center. Each boundary circle has eight marked points with a short tangent line at each "
       "of them, and an arrow that shows the counterclockwise direction.")


@figure("g16-lagr-torus-discs", size=(4.6, 2.35), panels=2, alt=ALT)
def discs(a, b):
    for c, r, j in zip((a, b), RADII, (1, 2)):
        c.region(r * np.stack([np.cos(np.linspace(0, TAU, 145)[:-1]), np.sin(np.linspace(0, TAU, 145)[:-1])], axis=1),
                 color="accent")
        c.circle((0, 0), r, color="accent", width=1.3)
        for k in range(8):
            u = k * TAU / 8
            p, v = r * np.array([math.cos(u), math.sin(u)]), np.array([-math.sin(u), math.cos(u)])
            c.segment(p - 0.13 * v, p + 0.13 * v, color="ink", width=1.0)
            c.point(p, r=1.7)
        s = np.linspace(TAU / 16 - 0.22, TAU / 16 + 0.10, 20)
        c.path(r * np.stack([np.cos(s), np.sin(s)], axis=1), color="accent", width=1.3, arrow="->")
        c.label((0, 0), str(j), pos="center")
        c.caption = f"the plane of $z_{j}$"
