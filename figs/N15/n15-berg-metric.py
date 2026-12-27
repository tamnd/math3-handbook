"""N15, Chapter 11, fig:berg-metric. Circles of one radius in the Bergman metric of the disc.

The program checks that every point of each circle has the Bergman distance log(2) / sqrt(2) from its center.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

R = 1 / 3
CENTERS = [0j] + [0.7 * np.exp(1j * np.pi * (k / 3 + 1 / 6)) for k in range(6)]
CENTERS += [0.9 * np.exp(1j * np.pi * (k + 0.5) / 6) for k in range(12)]
T = np.exp(1j * np.linspace(0, 2 * np.pi, 97))


def distance(z, w):
    return np.sqrt(2) * np.arctanh(np.abs((z - w) / (1 - np.conj(w) * z)))


CIRCLES = []
for p in CENTERS:
    points = (R * T + p) / (1 + np.conj(p) * R * T)
    assert np.allclose(distance(points, p), np.log(2) / np.sqrt(2)) and np.all(np.abs(points) < 1)
    m = p * (1 - R * R) / (1 - R * R * abs(p) ** 2)
    r = R * (1 - abs(p) ** 2) / (1 - R * R * abs(p) ** 2)
    assert np.allclose(np.abs(points - m), r)
    CIRCLES.append((m, r))
assert np.isclose(np.log(2) / np.sqrt(2), 0.490, atol=1e-3) and np.isclose(CIRCLES[0][1], 1 / 3)
for i, (m, r) in enumerate(CIRCLES):
    assert all(abs(m - q) > r + s for q, s in CIRCLES[:i])

ALT = ("The unit disc with 19 filled circles that do not meet, each with a dot for its center. The largest one is in the "
       "middle. Six circles around it are about half as large, and twelve small circles are near the edge. In the "
       "circles near the edge the dot is nearer to the edge of the disc than the middle of the circle.")


@figure("n15-berg-metric", size=(WIDE * 0.55, 2.9), alt=ALT)
def metric(c):
    c.view(-1.05, 1.05, -1.05, 1.05)
    c.circle((0, 0), 1, color="ink", width=1.2)
    for p, (m, r) in zip(CENTERS, CIRCLES):
        c.circle((m.real, m.imag), r, color=None, fill=tint("accent", 0.85), layer=0)
        c.circle((m.real, m.imag), r, color="accent", width=0.9)
        c.point((p.real, p.imag), r=1.7 if abs(p) < 0.8 else 1.0)
