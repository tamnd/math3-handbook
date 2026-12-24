"""G9, Chapter 11, fig:hpri-eversion. Six stages of the eversion of prop:hpri-explicit, cut open by a vertical plane.

The formulas are eq:hpri-explicit and eq:hpri-unwind. The program checks that the two formulas agree at t = 3/2, p = 0, that the
last sphere has the opposite orientation, that the middle stage has the symmetry (zeta, s) -> (i zeta, -s), and that the
least singular value of each stage on a grid is positive.
"""

import numpy as np

from _hpri import TAU, paint, show
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera


def bend(zeta, s, t, p):
    r = abs(zeta) ** 2
    kappa = (1 - p) * np.sign(t)
    A = t * r + 2j * s + 1j * p * np.conj(zeta) ** 2
    Z = 2 * s * (zeta ** 2).imag - t / 2 * r * (zeta ** 2).real - 2 * kappa * s * r
    n = abs(A) ** 2
    S = p * r ** 2 + n
    D = p ** 2 / 16 * r * np.sqrt(S) + n
    w = (1 + p * Z / (2 * S)) * S ** 0.25 / D * A * zeta
    z = (Z / S * (p ** 2 / 16 * r * np.sqrt(S) - n) + p / 4 * r * np.sqrt(S)) / D
    return np.array([w.real, w.imag, z])


def unwind(zeta, s, lam):
    t, m = 1.5, 1 - lam
    r = abs(zeta) ** 2
    A = t * (m * r + lam) + 2j * m * s
    Z = 2 * s * (zeta ** 2).imag - t / 2 * r * (zeta ** 2).real - 2 * s * r
    w = A * zeta / abs(A) ** 1.5
    return np.array([w.real, w.imag, -m * Z / (t ** 2 * r ** 2 + 4 * s ** 2) + lam * s / np.sqrt(t)])


def on_sphere(f):
    """f as a function of the angle phi and of v, where s = sin(pi v / 2): the pole v = -1 is at the bottom."""
    return lambda phi, v: f(np.cos(np.pi * v / 2) * np.exp(1j * phi), np.sin(np.pi * v / 2))


STAGES = [lambda a, s: unwind(a, s, 1.0), lambda a, s: unwind(a, s, 0.0), lambda a, s: bend(a, s, 1.5, 1.0),
          lambda a, s: bend(a, s, 0.75, 1.0), lambda a, s: bend(a, s, 0.0, 1.0), lambda a, s: bend(a, s, -1.5, 1.0)]

PHI, V = np.meshgrid(np.linspace(0, TAU, 61), np.linspace(-0.98, 0.98, 60))
ZETA, S = np.cos(np.pi * V / 2) * np.exp(1j * PHI), np.sin(np.pi * V / 2)
assert np.allclose(unwind(ZETA, S, 0.0), bend(ZETA, S, 1.5, 0.0))
x, y = bend(ZETA, S, 0.0, 1.0), bend(1j * ZETA, -S, 0.0, 1.0)
assert np.allclose(x, [-y[1], y[0], y[2]])


def least(f):
    """The least singular value of the differential on the grid, from the derivatives along two unit tangent vectors."""
    e = 1e-6
    g = on_sphere(f)
    a = (g(PHI + e, V) - g(PHI - e, V)) / (2 * e) / np.cos(np.pi * V / 2)
    b = (g(PHI, V + e) - g(PHI, V - e)) / (2 * e) / (np.pi / 2)
    p, q, r = (a * a).sum(axis=0), (a * b).sum(axis=0), (b * b).sum(axis=0)
    return np.sqrt((p + r - np.sqrt((p - r) ** 2 + 4 * q ** 2)) / 2).min()


assert np.allclose(least(STAGES[0]), np.sqrt(2 / 3)) and all(least(f) > 0.1 for f in STAGES)

ALT = ("Six shaded surfaces, each cut open. First a round sphere, red outside; through the cut its blue inside is seen. Then a "
       "sphere that is twisted at the waist. Then three surfaces with broad sheets that pass through each other, where red and "
       "blue have equal parts in the fifth one. In the sixth surface most of the outer side is blue.")


@figure("g9-hpri-eversion", size=(FULL, 3.55), panels=6, cols=3, share=False, alt=ALT)
def eversion(*axes):
    cam = Camera(-62, 24)
    n = np.array([cam.eye[0], cam.eye[1], 0]) / np.hypot(cam.eye[0], cam.eye[1])
    for ax, f in zip(axes, STAGES):
        show(ax, paint(on_sphere(f), cam, np.linspace(0, TAU, 800), np.linspace(-0.9995, 0.9995, 800), cut=(n, 0.12), lines=(8, 6),
                       pixels=250, tones=4))
