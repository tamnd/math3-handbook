"""G2, Chapter 3, fig:isp-screw.

A triangle and its images under the powers s, s^2, ..., s^6 of a screw motion s: the rotation by pi/3 about the
vertical axis l followed by the translation by a fixed step H along l. The grey curve is the helix of one vertex.

The method: s is the affine map x -> R x + H e3 with R the rotation by pi/3 about e3. The program checks that s
keeps distances, that R commutes with the translation along the axis (so the order of the two does not matter), and
that s^6 is the translation by 6 H e3, as the text says of the powers of a screw motion.
"""

import math

import numpy as np

from mhb.figlib import figure
from solidkit import rotation

TH, H, N = math.pi / 3, 0.5, 6
E3 = np.array([0.0, 0.0, 1.0])
R = rotation(E3, TH)
TRI = np.array([(1.0, 0.0, 0.0), (1.15, 0.55, 0.05), (1.05, 0.2, 0.45)])


def s(X, k=1):
    for _ in range(k):
        X = X @ R.T + H * E3
    return X


assert np.allclose(R @ (R.T), np.eye(3)) and abs(np.linalg.det(R) - 1) < 1e-12
assert np.allclose(R @ E3, E3)                                  # the rotation fixes the axis, so it commutes
assert np.allclose(s(TRI, 6), TRI + N * H * E3)                 # s^6 is a translation along the axis
for k in range(N + 1):
    T = s(TRI, k)
    assert all(abs(np.linalg.norm(T[i] - T[j]) - np.linalg.norm(TRI[i] - TRI[j])) < 1e-12
               for i in range(3) for j in range(3))

ALT = ("A vertical axis labelled l with seven triangles stacked around it. Each triangle is the one below it turned "
       "by a sixth of a full turn about the axis and lifted by the same step, so the seventh lies straight above the "
       "first, which is orange; the other six are blue. A grey helix passes through one vertex of each triangle.")


@figure("g2-isp-screw", size=(2.6, 3.2), view=(-60, 12), alt=ALT)
def screw(c):
    top = N * H + 0.55
    c.segment3((0, 0, -0.35), (0, 0, top), color="ink", width=0.8)
    c.label((0, 0, top), r"\ell", pos="above")
    t = np.linspace(0, N * TH, 240)
    p = TRI[0]
    helix = np.stack([p[0] * np.cos(t) - p[1] * np.sin(t), p[0] * np.sin(t) + p[1] * np.cos(t),
                      p[2] + H * t / TH], axis=1)
    for a, b in zip(helix[:-1], helix[1:]):
        c.segment3(a, b, color="muted", width=0.5)
    for k in range(N + 1):
        T = s(TRI, k)
        c.polygon3(T, fill="series2" if k == 0 else "series1", k=0.6, opacity=0.85, edge="ink", width=0.5)
        c.point(T[0], r=1.2)
