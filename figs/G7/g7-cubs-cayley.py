"""G7, Chapter 11, fig:cubs-cayley. Cayley's surface with its four singular points and its nine lines.

The four singular points are the corners of a regular tetrahedron. The weight MU of the last one puts the plane
x + y + z + w = 0 a third above it. The program checks that the nine lines lie on the surface.
"""

import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _cubs import Surface, chord, line, surface  # noqa: E402

from mhb.figlib import figure  # noqa: E402

F = lambda v: -(v[0] * v[1] * v[2] + v[3] * (v[0] * v[1] + v[0] * v[2] + v[1] * v[2]))
E = np.eye(4)
EDGES = [(E[i], E[j]) for i, j in itertools.combinations(range(4), 2)]
FLAT = [(E[0] - E[1], E[2] - E[3]), (E[0] - E[2], E[1] - E[3]), (E[0] - E[3], E[1] - E[2])]
for p, q in EDGES + FLAT:
    assert all(F(p + t * q) == 0 for t in range(-3, 4))
assert all(sum(p) == sum(q) == 0 for p, q in FLAT)

R, CENTRE, MU = 1.8, np.array([0, 0, 0.8]), 4
CORNERS = [np.array([np.cos(t), np.sin(t), 0]) for t in np.radians([90, 210, 330])] + [np.array([0, 0, 2 ** 0.5])]
AT = [(c - CENTRE) / R for c in CORNERS]
M = np.linalg.inv(np.column_stack([m * np.append(p, 1) for m, p in zip((1, 1, 1, MU), AT)]))

ALT = ("A surface with a closed part in the middle that looks like a swollen tetrahedron with four sharp corners. At each "
       "corner the surface goes on in a cone. Six dark lines run along the edges of the tetrahedron, and three thinner "
       "lines form a triangle above it. The corners are marked.")


@figure("g7-cubs-cayley", size=(3.6, 3.4), view=(-80, 35), alt=ALT)
def cayley(cv):
    S = Surface(F, M)
    surface(cv, S, n=300)
    for p, q in EDGES:
        line(cv, S, chord(S, p, q), width=1.1, hidden=0.5)
    for p, q in FLAT:
        line(cv, S, chord(S, p, q), width=1.1)
    for p in AT:
        cv.point(p, color="ink", r=2.2)
