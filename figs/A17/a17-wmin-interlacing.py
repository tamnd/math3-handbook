"""A17, Chapter 2, fig:wmin-interlacing. The eigenvalues of the path P4 and of its subgraph P3.

The upper row shows the eigenvalues 2 cos(k pi/5), k = 1, ..., 4, of the adjacency matrix of the path with four
vertices. The lower row shows sqrt 2, 0, -sqrt 2, the eigenvalues of the path with three vertices, the principal
submatrix without the vertex 4. The shaded strips run from lambda_{i+1}(P4) to lambda_i(P4) and hold one eigenvalue
of P3 each. The method: numpy computes both spectra from the matrices, and the program checks them against the
closed forms and checks the chain of interlacing.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint


def path(n):
    return np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)


L4 = np.sort(np.linalg.eigvalsh(path(4)))[::-1]
L3 = np.sort(np.linalg.eigvalsh(path(3)))[::-1]
assert np.allclose(L4, 2 * np.cos(np.arange(1, 5) * np.pi / 5))
assert np.allclose(L3, [np.sqrt(2), 0, -np.sqrt(2)])
assert np.allclose(path(4)[:3, :3], path(3))
for i in range(3):
    assert L4[i] >= L3[i] >= L4[i + 1]

ALT = ("Two rows of points on a number line from -2 to 2. The upper row, P 4, has dots at about 1.62, 0.62, -0.62 "
       "and -1.62. The lower row, P 3, has dots at 1.41, 0 and -1.41. Three shaded strips run between neighbouring "
       "dots of the upper row, and each strip holds exactly one dot of the lower row.")

S = 1.3   # the length on the page of one unit


@figure("a17-wmin-interlacing", size=(FULL, 1.5), alt=ALT)
def interlacing(cv):
    for i in range(3):
        k = 0.82 if i % 2 == 0 else 0.9
        cv.region([(S * L4[i + 1], -0.15), (S * L4[i], -0.15), (S * L4[i], 1.15), (S * L4[i + 1], 1.15)],
                  color="accent", k=k)
    for y in (0, 1):
        cv.segment((-2.3 * S, y), (2.3 * S, y), color="muted", width=style.CONSTR)
    for t in (-2, -1, 0, 1, 2):
        cv.tick((S * t, -0.55), (0, 1))
        cv.label((S * t, -0.55), str(t), pos="below", size="footnotesize", gap=2.6)
    cv.segment((-2.3 * S, -0.55), (2.3 * S, -0.55), color="ink", width=style.AXIS)
    for x in L4:
        cv.point((S * x, 1), color="accent", r=2.2)
        cv.label((S * x, 1), f"{x:.3f}".rstrip("0"), pos="above", size="scriptsize", gap=3.5)
    names = [r"\sqrt{2}", "0", r"-\sqrt{2}"]
    for x, s in zip(L3, names):
        cv.point((S * x, 0), color="ink", r=2.2)
        cv.label((S * x, 0), s, pos="below", size="scriptsize", gap=3.2)
    cv.label((-2.3 * S, 1), "P_4", pos="left")
    cv.label((-2.3 * S, 0), "P_3", pos="left")
