"""G9, Chapter 11, fig:hpri-test. The least singular value of the differential along the first half of the eversion.

The differential is taken from the unit sphere, with a grid of points and central differences. The dashed curve belongs
to the family (x, y, (1 - 2t) z); its least singular value is |1 - 2t|, at the equator.
"""

import numpy as np

from mhb.figlib import WIDE, figure

TAU = 2 * np.pi

PHI, B = np.meshgrid(np.arange(180) / 180 * TAU, (np.arange(121) + 0.5) / 121 * np.pi - np.pi / 2)


def singular(f):
    e = 1e-5

    def g(phi, b):
        return f(np.cos(b) * np.exp(1j * phi), np.sin(b))
    a = (g(PHI + e, B) - g(PHI - e, B)) / (2 * e) / np.cos(B)
    b = (g(PHI, B + e) - g(PHI, B - e)) / (2 * e)
    p, q, r = (a * a).sum(axis=0), (a * b).sum(axis=0), (b * b).sum(axis=0)
    return np.sqrt((p + r - np.sqrt((p - r) ** 2 + 4 * q ** 2)) / 2).min()


def bend(zeta, s, t, p):
    r = abs(zeta) ** 2
    A = t * r + 2j * s + 1j * p * np.conj(zeta) ** 2
    Z = 2 * s * (zeta ** 2).imag - t / 2 * r * (zeta ** 2).real - 2 * (1 - p) * s * r
    n = abs(A) ** 2
    S = p * r ** 2 + n
    D = p ** 2 / 16 * r * np.sqrt(S) + n
    w = (1 + p * Z / (2 * S)) * S ** 0.25 / D * A * zeta
    return np.array([w.real, w.imag, (Z / S * (p ** 2 / 16 * r * np.sqrt(S) - n) + p / 4 * r * np.sqrt(S)) / D])


def unwind(zeta, s, lam):
    t, m = 1.5, 1 - lam
    r = abs(zeta) ** 2
    A = t * (m * r + lam) + 2j * m * s
    Z = 2 * s * (zeta ** 2).imag - t / 2 * r * (zeta ** 2).real - 2 * s * r
    w = A * zeta / abs(A) ** 1.5
    return np.array([w.real, w.imag, -m * Z / (t ** 2 * r ** 2 + 4 * s ** 2) + lam * s / np.sqrt(t)])


X = np.linspace(0, 1, 41)
PARTS = [[singular(lambda a, s: unwind(a, s, 1 - x)) for x in X], [singular(lambda a, s: bend(a, s, 1.5, x)) for x in X],
         [singular(lambda a, s: bend(a, s, 1.5 * (1 - x), 1.0)) for x in X]]
LEAST = min(map(min, PARTS))
assert np.allclose(PARTS[0][0], np.sqrt(2 / 3), atol=1e-4)
assert np.allclose(PARTS[0][-1], PARTS[1][0]) and np.allclose(PARTS[1][-1], PARTS[2][0])
assert 0.105 < LEAST < 0.115

ALT = ("A graph over three equal intervals. A solid curve starts at 0.82 and falls to 0.17 at the first mark. It rises to 0.24, "
       "falls to 0.11 at the second mark and ends at 0.40. A dashed line falls straight from 1 to 0 in the middle and rises straight to 1.")


@figure("g9-hpri-test", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def test(ax):
    for x in (1, 2, 3):
        ax.segment((x, 0), (x, 1), color="light", width=0.6)
    for y in (0.5, 1):
        ax.segment((0, y), (3, y), color="light", width=0.6)
        ax.label((0, y), "1" if y == 1 else "0.5", pos="left")
    ax.segment((0, 0), (3, 0), width=0.7)
    ax.segment((0, 0), (0, 1), width=0.7)
    ax.label((0, 0), "0", pos="left")
    for x, name in enumerate(("F^1", "F^0", "F_{3/2,1}", "F_{0,1}")):
        ax.label((x, 0), name, pos="below")
    full = np.linspace(0, 3, 121)
    ax.path(np.stack([full, abs(1 - 2 * full / 3)], axis=1), color="series2", width=0.9, dash="dashed")
    for i, part in enumerate(PARTS):
        ax.path(np.stack([X + i, part], axis=1), color="series1", width=1.2)
