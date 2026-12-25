"""G7, Chapter 11, fig:cubs-clebsch. The Clebsch diagonal surface with its 27 lines.

The lines come from the formulas of prop:cubs-clebsch. The program checks that they lie on the surface, that they are 27
different lines, and that all of them pass through the ball that is drawn.
"""

import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _cubs import Surface, chord, key, line, surface  # noqa: E402

from mhb.figlib import figure  # noqa: E402

RHO = (5 ** 0.5 - 1) / 2
unit = lambda *v: np.array(v, float) / np.linalg.norm(v)
BASE = np.column_stack([unit(1, -1, 0, 0, 0), unit(1, 1, -2, 0, 0), unit(1, 1, 1, -1.5, -1.5), unit(0, 0, 0, 1, -1)])
F = lambda v: float(((BASE @ v) ** 3).sum())                       # coordinates in the space x0 + ... + x4 = 0


def lines():
    """Bases of the 27 lines in the coordinates of BASE."""
    out, zeta = [], np.exp(2j * np.pi / 5)
    for m in range(5):
        i, *rest = [n for n in range(5) if n != m]
        for j in rest:
            k, l = [n for n in rest if n != j]
            p, q = np.zeros(5), np.zeros(5)
            p[i], p[j], q[k], q[l] = 1, -1, 1, -1
            out.append((p, q))
    assert abs(2 * zeta.real - RHO) < 1e-12
    for perm in itertools.permutations(range(1, 5)):
        if perm[0] < perm[3]:                                       # each circle once
            order = np.argsort((0,) + perm)
            w = zeta ** order
            assert all(abs(x.sum()) < 1e-12 for x in (w.real, w.imag))
            out.append((w.real, w.imag))
    return [(BASE.T @ p, BASE.T @ q) for p, q in out]


LINES = lines()
for p, q in LINES:
    assert all(abs(F(p + t * q)) < 1e-12 for t in range(-2, 3))
KEYS = {tuple(np.round(key(p, q), 6) + 0.0) for p, q in LINES}
assert len(LINES) == len(KEYS) == 27

T, R = np.radians(75), 3.4
M = np.column_stack([[R, 0, 0, 0], [0, R, 0, 0], [0, 0, -R * np.sin(T), R * np.cos(T)], [0, 0, np.cos(T), np.sin(T)]])
ALT = ("A smooth curved surface with several openings, like a body with wide funnels, cut off by a ball. Many straight "
       "dark lines lie on it and cross each other.")


@figure("g7-cubs-clebsch", size=(3.8, 3.4), view=(-90, 30), alt=ALT)
def clebsch(cv):
    S = Surface(F, M)
    ends = [chord(S, p, q) for p, q in LINES]
    assert None not in ends
    surface(cv, S, n=300)
    for e in ends:
        line(cv, S, e, width=0.9)
