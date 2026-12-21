"""A8, Chapter 2, fig:msk-real-complex. The rotation through 120 degrees: no real eigenline, two complex ones.

The program checks that the rotation r has characteristic polynomial x^2 + x + 1, whose discriminant -3 is negative,
so that r has no real eigenvalue and moves every real line; that the line of (1, 0) goes to two other lines under r
and r^2; and that over C the vectors (1, -i) and (1, i) are eigenvectors with the eigenvalues w = e^{2 pi i/3} and
w^2, so that the plane splits over C into two invariant lines.
"""

import cmath
import math

from mhb.figlib import FULL, figure

T = 2 * math.pi / 3
R = [[math.cos(T), -math.sin(T)], [math.sin(T), math.cos(T)]]
tr = R[0][0] + R[1][1]
det = R[0][0] * R[1][1] - R[0][1] * R[1][0]
assert abs(tr + 1) < 1e-12 and abs(det - 1) < 1e-12 and tr * tr - 4 * det < 0


def app(v):
    return (R[0][0] * v[0] + R[0][1] * v[1], R[1][0] * v[0] + R[1][1] * v[1])


V = [(1.0, 0.0)]
V.append(app(V[0]))
V.append(app(V[1]))
for a in range(3):
    for b in range(a + 1, 3):
        assert abs(V[a][0] * V[b][1] - V[a][1] * V[b][0]) > 0.5
W = cmath.exp(2j * math.pi / 3)
for vec, lam in (((1, -1j), W), ((1, 1j), W * W)):
    img = app(vec)
    assert all(abs(img[i] - lam * vec[i]) < 1e-12 for i in range(2))

ALT = ("Two panels. Left: the real plane with a vector v and its images r v and r squared v at 120 degree steps, and "
       "the three different lines through them, so no line is kept. Right: the complex plane with the unit circle and "
       "the two eigenvalues omega and omega squared of r, labeled with the eigenvectors (1, -i) and (1, i).")


@figure("a8-msk-real-complex", size=(FULL, 1.9), alt=ALT)
def real_complex(c):
    names = ["v", "rv", "r^2v"]
    where = ["above", "right", "left"]
    for v, name, pos in zip(V, names, where):
        c.segment((-1.6 * v[0], -1.6 * v[1]), (1.6 * v[0], 1.6 * v[1]), color="series1", width=0.6, dash="dashed")
        c.arrow((0, 0), (1.2 * v[0], 1.2 * v[1]), color="ink", width=1.0)
        c.label((1.2 * v[0], 1.2 * v[1]), name, pos=pos, size="footnotesize")
    c.arc((0, 0), 0.45, 0, 120, color="muted", width=0.6, arrow="->")
    c.label((0.45, 0.45), r"120^\circ", pos="above right", color="muted", size="scriptsize")
    c.text((0, -1.85), "real plane: no invariant line", size="footnotesize")
    ox = 6.4
    c.segment((ox - 1.6, 0), (ox + 1.6, 0), color="light", width=0.5)
    c.segment((ox, -1.5), (ox, 1.5), color="light", width=0.5)
    c.circle((ox, 0), 1.1, color="muted", width=0.6)
    for z, name, pos in ((W, r"\omega \text{ on } (1, -i)", "above left"), (W * W, r"\omega^2 \text{ on } (1, i)",
                                                                        "below left")):
        p = (ox + 1.1 * z.real, 1.1 * z.imag)
        c.point(p, None, color="series2", r=2.2)
        c.label(p, name, pos=pos, color="series2", size="footnotesize")
    c.label((ox + 1.1, 0), "1", pos="below right", color="muted", size="scriptsize")
    c.label((ox, -1.85), r"\text{eigenvalues in } \mathbb{C}", pos="center", size="footnotesize")
