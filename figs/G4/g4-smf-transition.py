"""G4, Chapter 1, fig:smf-transition.

The transition map u -> u/|u|^2 of the two stereographic charts of S^2, on the punctured plane. (a) A polar grid:
the circles of radii 0.5, 1 and 2 and eight rays, with the sector between the angles 0 and pi/4 and the radii
0.5 and 1 shaded. (b) The image of the grid: each ray goes to itself, the circle of radius r goes to the circle of
radius 1/r, and the shaded sector goes to the sector between the radii 1 and 2. The unit circle is fixed.

The program checks that the map is its own inverse, sends the circle of radius r to that of radius 1/r, keeps each
ray, and has the Jacobian determinant -1/|u|^4 (central differences at 200 random points).
"""

import math

import numpy as np

from g4kit import inversion
from mhb.figlib import FULL, figure

rng = np.random.default_rng(3)
for _ in range(200):
    u = rng.uniform(-2, 2, size=2)
    if u @ u < 0.04:
        continue
    assert np.allclose(inversion(inversion(u)), u, atol=1e-12)
    v = inversion(u)
    assert abs(np.linalg.norm(v) * np.linalg.norm(u) - 1) < 1e-12
    assert abs(u[0] * v[1] - u[1] * v[0]) < 1e-12 and u @ v > 0
    h = 1e-6
    J = np.column_stack([(inversion(u + h * e) - inversion(u - h * e)) / (2 * h) for e in np.eye(2)])
    assert abs(np.linalg.det(J) + 1 / (u @ u) ** 2) < 1e-5 * (1 + 1 / (u @ u) ** 2)

RADII = (0.5, 1.0, 2.0)
COLS = ("series3", "ink", "series1")
ANGLES = [k * math.pi / 4 for k in range(8)]


def sector(r0, r1, a0, a1, n=30):
    out = [(r0 * math.cos(t), r0 * math.sin(t)) for t in np.linspace(a0, a1, n)]
    out += [(r1 * math.cos(t), r1 * math.sin(t)) for t in np.linspace(a1, a0, n)]
    return out


ALT = ("Two panels of the plane. On the left, three circles about the origin, of radii one half, one and two, with "
       "eight rays and a small shaded piece between the inner two circles. On the right, the image under u over "
       "the square of its length: the same three circles with the inner and outer ones exchanged in colour, the "
       "same rays, and the shaded piece now between the radii one and two.")


@figure("g4-smf-transition", size=(FULL, 2.4), panels=2, alt=ALT)
def transition(a, b):
    for ax, swap in ((a, False), (b, True)):
        ax.region(sector(1.0, 2.0, 0, math.pi / 4) if swap else sector(0.5, 1.0, 0, math.pi / 4), color="series2",
                  k=0.35)
        for r, col in zip(RADII, COLS):
            rr = 1 / r if swap else r
            ax.circle((0, 0), rr, color=col, width=0.8 if r != 1 else 1.0)
        for t in ANGLES:
            ax.segment((0.12 * math.cos(t), 0.12 * math.sin(t)), (2.3 * math.cos(t), 2.3 * math.sin(t)),
                       color="muted", width=0.4)
        ax.point((0, 0), hollow=True)
        ax.view(-2.5, 2.5, -2.5, 2.5)
    a.label((0.5 * math.cos(1.95), 0.5 * math.sin(1.95)), "0.5", pos="above left", color="series3", size="footnotesize", halo=True)
    a.label((2 * math.cos(1.95), 2 * math.sin(1.95)), "2", pos="above left", color="series1", size="footnotesize")
    b.label((2 * math.cos(1.95), 2 * math.sin(1.95)), "2", pos="above left", color="series3", size="footnotesize")
    b.label((0.5 * math.cos(1.95), 0.5 * math.sin(1.95)), "0.5", pos="above left", color="series1", size="footnotesize", halo=True)
    a.label((0, -2.4), r"\mathbf{u}", pos="below")
    b.label((0, -2.4), r"\mathbf{u}/\lVert\mathbf{u}\rVert^2", pos="below")
