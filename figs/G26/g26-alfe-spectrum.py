"""G26, Chapter 7, fig:alfe-spectrum. The eigenvalues of the matrix A of the proof for three classes.

Square class, c = (1, 1, 1, 1): A = M/2 with M the matrix of the 4-cycle. Regular pentagon, c = (1, ..., 1):
M has -2 cot(72) on the diagonal and 1 / sin(72) for neighbours, and A = M / (2 tan 36). Cube class with
C_3 = [-1, 1]^3 and c = (1, ..., 1): M is the matrix of the octahedron graph (M_ij = 1 for facets that meet) and
A = M/4. The program computes the eigenvalues with numpy and checks them against 1, 0, 0, -1; 1, 0, 0, -phi, -phi;
1, 0, 0, 0, -1/2, -1/2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def cycle(n):
    m = np.zeros((n, n))
    for i in range(n):
        m[i, (i + 1) % n] = m[(i + 1) % n, i] = 1
    return m


SQUARE = cycle(4) / 2
t72 = math.radians(72)
PENT = (cycle(5) / math.sin(t72) - 2 / math.tan(t72) * np.eye(5)) / (2 * math.tan(math.radians(36)))
OCTA = np.ones((6, 6)) - np.eye(6)
for i in range(3):
    OCTA[i, i + 3] = OCTA[i + 3, i] = 0
CUBE = OCTA / 4
PHI = (1 + math.sqrt(5)) / 2
ROWS = [("square", SQUARE, [1, 0, 0, -1]), ("pentagon", PENT, [1, 0, 0, -PHI, -PHI]),
        ("cube", CUBE, [1, 0, 0, 0, -0.5, -0.5])]
for _, a, want in ROWS:
    assert np.allclose(sorted(np.linalg.eigvalsh(a)), sorted(want), atol=1e-12)
    assert np.allclose(a @ np.ones(len(a)), np.ones(len(a)))

ALT = ("Three horizontal number lines from -2 to 1.5, one under the other, labelled square, pentagon and cube. A "
       "shaded band covers the interval from 0 to 1 on all three. Square: dots at 1, 0 and -1, with a double mark at "
       "0. Pentagon: dots at 1, 0 and about -1.62, with double marks at 0 and -1.62. Cube: dots at 1, 0 and -0.5, "
       "with a triple mark at 0 and a double mark at -0.5.")


@figure("g26-alfe-spectrum", size=(FULL, 1.9), panels=1, alt=ALT)
def spectrum(c):
    c.view(-3.2, 1.9, -0.45, 2.6)
    c.region([(0, -0.25), (1, -0.25), (1, 2.35), (0, 2.35)], color="muted", k=0.85)
    for row, (name, _, vals) in enumerate(ROWS):
        y = 2.0 - row * 1.0
        c.segment((-2.0, y), (1.5, y), color="muted", width=0.5)
        for x in (-2, -1, 0, 1):
            c.tick((x, y), (0, 1), length=3.0)
        c.text((-2.15, y), name, pos="left")
        for v in sorted(set(round(x, 9) for x in vals)):
            m = sum(1 for x in vals if abs(x - v) < 1e-6)
            c.point((v, y), r=2.0, color="accent" if abs(v - 1) < 1e-9 else "ink")
            if m > 1:
                c.segment((v, y + 0.12), (v, y + 0.12 + 0.1 * m), color="ink", width=1.6)
                c.label((v, y + 0.12 + 0.1 * m), str(m), pos="right", size="small", gap=1.5)
    for x in (-2, -1, 0, 1):
        c.label((x, -0.05), str(x), pos="below", size="small")
