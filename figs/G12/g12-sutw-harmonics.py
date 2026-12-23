"""G12, Chapter 6, fig:sutw-harmonics.

A basis of the harmonic polynomials of degree 0, 1, 2 and 3 on the sphere, one row for each degree, shaded where the
polynomial is positive.

The program checks with second differences, which are exact for the degree 3, that each polynomial is harmonic, and that
the 2l + 1 polynomials of a row are linearly independent.
"""

import numpy as np

from _sutw import Eye, signs
from mhb.figlib import FULL, figure

ROWS = [
    [("1", lambda x, y, z: 1.0 + 0 * x)],
    [("y", lambda x, y, z: y), ("z", lambda x, y, z: z), ("x", lambda x, y, z: x)],
    [("xy", lambda x, y, z: x * y), ("yz", lambda x, y, z: y * z), ("2z^2 - x^2 - y^2", lambda x, y, z: 2 * z * z - x * x - y * y),
     ("xz", lambda x, y, z: x * z), ("x^2 - y^2", lambda x, y, z: x * x - y * y)],
    [("y(3x^2 - y^2)", lambda x, y, z: y * (3 * x * x - y * y)), ("xyz", lambda x, y, z: x * y * z),
     ("y(5z^2 - |v|^2)", lambda x, y, z: y * (4 * z * z - x * x - y * y)),
     ("z(5z^2 - 3|v|^2)", lambda x, y, z: z * (2 * z * z - 3 * x * x - 3 * y * y)),
     ("x(5z^2 - |v|^2)", lambda x, y, z: x * (4 * z * z - x * x - y * y)),
     ("z(x^2 - y^2)", lambda x, y, z: z * (x * x - y * y)), ("x(x^2 - 3y^2)", lambda x, y, z: x * (x * x - 3 * y * y))],
]
P = np.random.default_rng(6).uniform(-1, 1, (3, 40))
for l, row in enumerate(ROWS):
    assert len(row) == 2 * l + 1
    for _, f in row:
        lap = sum(f(*(P + e[:, None])) + f(*(P - e[:, None])) - 2 * f(*P) for e in np.eye(3))
        assert np.abs(lap).max() < 1e-12
        assert np.allclose(f(*(2 * P)), 2**l * f(*P))
    assert np.linalg.matrix_rank(np.array([f(*P) for _, f in row])) == 2 * l + 1
ALT = ("Four rows with 1, 3, 5 and 7 spheres. Each sphere has shaded and white parts: half spheres in the second row, four "
       "parts or three zones in the third row, and six or eight parts or zones in the last row.")
DX, DY = 2.36, 2.72


@figure("g12-sutw-harmonics", size=(FULL, 3.5), alt=ALT)
def picture(c):
    eye = Eye()
    for l, row in enumerate(ROWS):
        c.label((-3 * DX - 1.35, -l * DY), f"l = {l}", pos="left", gap=1)
        for i, (name, f) in enumerate(row):
            o = ((i - l) * DX, -l * DY)
            signs(c, lambda v, f=f: f(*v), eye, o)
            c.label((o[0], o[1] - 1), name, pos="below", gap=1.5, size="scriptsize")
