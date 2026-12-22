"""G7, Chapter 11, fig:cubs-opening. The three pairings of the coordinates and the 27 lines of the Fermat surface.

The program checks that each of the 27 lines lies on the surface, that they are different, and that three are real.
"""

import cmath
import itertools

import numpy as np

from mhb.figlib import FULL, figure

ZETA = cmath.exp(2j * cmath.pi / 3)
PAIRS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
NAMES = "xyzw"
keys, real = set(), 0
for (i, j), (k, l) in PAIRS:
    for a, b in itertools.product(range(3), repeat=2):
        p, q = np.zeros(4, complex), np.zeros(4, complex)
        p[i], p[j], q[k], q[l] = -ZETA ** a, 1, -ZETA ** b, 1
        assert all(abs(((s * p + t * q) ** 3).sum()) < 1e-9 for s, t in ((1, 0), (0, 1), (2, -1), (1, 3)))
        v = [p[m] * q[n] - p[n] * q[m] for m, n in itertools.combinations(range(4), 2)]
        v = np.array(v) / next(c for c in v if abs(c) > 1e-9)
        keys.add(tuple(complex(round(c.real, 6), round(c.imag, 6)) + 0 for c in v))
        real += all(abs(c.imag) < 1e-9 for c in v)
assert len(keys) == 27 and real == 3

ALT = ("Three square tables with three rows and three columns each. Above each table four dots with the letters x, y, z, "
       "w are joined in two pairs, in a different way each time. One cell of each table is coloured.")


@figure("g7-cubs-opening", size=(FULL, 2.55), panels=3, alt=ALT)
def opening(cvs):
    for cv, pair in zip(cvs, PAIRS):
        cv.view(-0.75, 3.55, -3.55, 2.85)
        for a, b in itertools.product(range(3), repeat=2):
            cv.polygon([(a, -b), (a + 1, -b), (a + 1, -b - 1), (a, -b - 1)], fill="accent" if a == b == 0 else None,
                       color="ink", width=0.6)
        for n, t in enumerate(("1", r"\zeta", r"\zeta^2")):
            cv.label((n + 0.5, 0), t, pos="above")
            cv.label((0, -n - 0.5), t, pos="left")
        cv.label((3, 0), r"\omega", pos="above right", gap=1)
        cv.label((0, -3), r"\omega'", pos="below left", gap=1)
        X = [0.15 + 0.9 * n for n in range(4)]
        for n, (i, j) in enumerate(pair):
            h, s = 0.38 + 0.26 * (j - i - 1), np.linspace(0, 1, 30)
            cv.path([(X[i] + u * (X[j] - X[i]), 1.62 + 4 * h * u * (1 - u)) for u in s], color="ink", width=1.0)
        for n in range(4):
            cv.point((X[n], 1.62), color="ink", r=1.8)
            cv.label((X[n], 1.62), NAMES[n], pos="below")
