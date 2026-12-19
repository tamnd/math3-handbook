"""N5, Chapter 12, fig:gz-chain.

A path gamma(s) = (4s, 1.2 sin(pi s)) from z_0 = 0 to z_5 = 4 and six discs D_0, ..., D_5 centred at the points
z_j = gamma(j/5). Each disc has the radius 0.9 times the distance from its centre to the nearest of three singular
points, so it lies inside the disc of convergence of the element at its centre, and each centre z_{j+1} lies in the
disc D_j.

The method: the program computes the radii as the distances to the singular points, and checks that z_{j+1} lies
in D_j, that the piece of the path from z_j to z_{j+1} lies in D_j, and that no disc contains a
singular point.
"""

import math

from mhb.figlib import FULL, figure

SING = [(2.0, 0.1), (0.5, 1.75), (3.7, -0.75)]


def gam(s):
    return (4 * s, 1.2 * math.sin(math.pi * s))


CENTERS = [gam(j / 5) for j in range(6)]
RADII = [0.9 * min(math.dist(z, q) for q in SING) for z in CENTERS]
for j in range(5):
    assert math.dist(CENTERS[j + 1], CENTERS[j]) < RADII[j]
    for k in range(21):
        p = gam((j + k / 20) / 5)
        assert math.dist(p, CENTERS[j]) < RADII[j]
for z, r in zip(CENTERS, RADII):
    assert all(math.dist(z, q) > r for q in SING)

ALT = ("An arch shaped path from the point 0 to the point 4, six circles centred at points along the path, each "
       "close to one of three crosses that mark singular points, and each containing the centre of the next one.")


@figure("n5-gz-chain", size=(FULL * 0.62, 1.85), aspect="equal", alt=ALT)
def chain(c):
    c.view(-1.9, 5.3, -1.75, 2.5)
    for z, r in zip(CENTERS, RADII):
        c.circle(z, r, color="muted")
    c.curve([gam(k / 120) for k in range(121)], color="accent")
    for j, z in enumerate(CENTERS):
        c.point(z, label=f"z_{j}" if j in (0, 5) else None, pos="below right" if j == 5 else "below")
    for q in SING:
        c.label(q, r"\times", pos="center", halo=True)  # some marks sit close to a circle
    c.label((CENTERS[0][0] - RADII[0] * 0.71, CENTERS[0][1] + RADII[0] * 0.71), "D_0", pos="above left",
            size="footnotesize")
    c.label((CENTERS[5][0] + RADII[5] * 0.71, CENTERS[5][1] + RADII[5] * 0.71), "D_5", pos="above right",
            size="footnotesize")
