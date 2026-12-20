"""A8, Chapter 1, fig:rgal-opening. The six symmetries of the triangle and their matrices in the standard basis.

The vertex 1 is at (0, 1) and the vertices 2 and 3 are at the angles 210 and 330 degrees. The program builds r, the
rotation through 120 degrees, and s_1, the reflection in the vertical axis, and the products r^2, s_2 = s_1 r and
s_3 = r s_1. It checks r^3 = I and s_i^2 = I, that r sends the vertex 1 to 2, 2 to 3 and 3 to 1, and that s_i keeps
the vertex i. Each panel shows where the symmetry sends the labeled vertices, and the matrix of the symmetry.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

VERT = {i: np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for i, a in ((1, 90), (2, 210), (3, 330))}
c3, s3 = -0.5, math.sqrt(3) / 2
R = np.array([[c3, -s3], [s3, c3]])
S1 = np.array([[-1.0, 0.0], [0.0, 1.0]])
I2 = np.eye(2)
ELEMENTS = [("1", I2), ("r", R), ("r^2", R @ R), ("s_1", S1), ("s_2", S1 @ R), ("s_3", R @ S1)]


def image(m, i):
    """The vertex to which the matrix m sends the vertex i."""
    q = m @ VERT[i]
    return next(j for j in VERT if np.allclose(VERT[j], q))


assert np.allclose(R @ R @ R, I2)
assert [image(R, i) for i in (1, 2, 3)] == [2, 3, 1]
for k, (name, m) in enumerate(ELEMENTS[3:], start=1):
    assert np.allclose(m @ m, I2), name
    assert image(m, k) == k, name
assert len({tuple(np.round(m, 9).ravel()) for _, m in ELEMENTS}) == 6


def entry(x):
    """The TeX of an entry: 0, 1, 1/2 or sqrt(3)/2, with its sign."""
    sign = "-" if x < -1e-9 else ""
    for v, tex in ((0.0, "0"), (1.0, "1"), (0.5, r"\tfrac{1}{2}"), (s3, r"\tfrac{\sqrt{3}}{2}")):
        if abs(abs(x) - v) < 1e-9:
            return sign + tex if v else "0"
    raise ValueError(x)


def matrix(m):
    return (r"\begin{pmatrix} " + entry(m[0, 0]) + " & " + entry(m[0, 1]) + r" \\ " + entry(m[1, 0]) + " & "
            + entry(m[1, 1]) + r" \end{pmatrix}")


ALT = ("Six panels in two rows. Each shows the triangle with the vertex labels moved by one symmetry, and its two by "
       "two matrix. Top row: the identity, r with the labels 3, 1, 2 at the places of 1, 2, 3, and r squared. Bottom "
       "row: the reflections s 1, s 2 and s 3, each with its mirror line dashed through the vertex it keeps.")


@figure("a8-rgal-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    rad = 0.75
    for k, (name, m) in enumerate(ELEMENTS):
        x0, y0 = 4.6 * (k % 3), -2.6 * (k // 3)
        pts = [(x0 + rad * VERT[i][0], y0 + rad * VERT[i][1]) for i in (1, 2, 3)]
        c.polygon(pts, color="ink", width=0.7)
        if k >= 3:
            v = VERT[k - 2]
            c.segment((x0 - 1.15 * rad * v[0], y0 - 1.15 * rad * v[1]), (x0 + 1.25 * rad * v[0], y0 + 1.25 * rad * v[1]),
                      color="muted", width=0.5, dash="dashed")
        for i in (1, 2, 3):
            q = m @ VERT[i]
            col = "accent" if i == 1 else "ink"
            c.point((x0 + rad * q[0], y0 + rad * q[1]), str(i), pos=math.degrees(math.atan2(q[1], q[0])), color=col,
                    size="scriptsize")
        c.label((x0 - 1.2, y0 + 0.75), name, pos="center", size="small")
        c.label((x0 + 2.0, y0 - 0.05), matrix(m), pos="center", size="scriptsize", box=(1.55, 0.85))
