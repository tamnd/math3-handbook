"""F14, Chapter 10, fig:tnfg-family. Two elements of S_3 and their maps on K, L and V.

The program takes a rotation c and a reflection t of the plane, permutes the corners of a triangle with them, and reads
the sign of the permutation from the determinant. It checks the relations of S_3.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

w = 2 * np.pi / 3
C = np.array([[np.cos(w), -np.sin(w)], [np.sin(w), np.cos(w)]])
T = np.array([[-1.0, 0.0], [0.0, 1.0]])
assert np.allclose(C @ C @ C, np.eye(2)) and np.allclose(T @ C @ T, C @ C)
CORNERS = [np.array([np.cos(a), np.sin(a)]) for a in (np.pi / 2, np.pi / 2 + w, np.pi / 2 + 2 * w)]
ROWS = []
for name, g in (("c", C), ("t", T)):
    image = [next(j for j, q in enumerate(CORNERS) if np.allclose(g @ p, q)) for p in CORNERS]
    ROWS.append((name, g, image, round(np.linalg.det(g))))
assert [r[2] for r in ROWS] == [[1, 2, 0], [0, 2, 1]] and [r[3] for r in ROWS] == [1, -1]

ALT = ("A table with the rows c and t. The first column has a triangle with the corners 1 on top, 2 on the lower left and "
       "3 on the lower right. For c three bent arrows turn 1 to 2, 2 to 3 and 3 to 1. For t a dashed vertical mirror line "
       "goes through 1, and an arrow with two heads joins 2 and 3. The next columns are K, L and V, with a grey arrow for a "
       "vector v and a coloured arrow for its image. On the line K both elements keep v. On the line L the element c keeps "
       "v, and t turns it around. In the plane V the element c turns v by 120 degrees, and t reflects it.")


@figure("f14-tnfg-family", size=(FULL, 2.45), alt=ALT)
def family(a):
    for x, name in ((4.4, "K"), (7.4, "L"), (10.7, "V")):
        a.label((x, 1.75), name, pos="center", size="small")
    a.path([(-0.9, 1.4), (12.2, 1.4)], color="ink", width=style.CONSTR)
    v = np.array([0.98, 0.3])
    for k, (name, g, image, sign) in enumerate(ROWS):
        y = -0.1 - 2.9 * k
        o = np.array([1.2, y - 0.1])
        a.label((-0.55, y), name, pos="center", size="small", color="accent")
        p = [o + 0.85 * q for q in CORNERS]
        a.polygon(p, color="ink", width=style.VECTOR)
        for i, q in enumerate(CORNERS):
            side = 0.18 if name == "t" and i == 0 else 0        # beside the mirror line
            a.label(o + 1.12 * q + (side, 0), str(i + 1), pos="center", size="footnotesize")
        if name == "c":
            for i, j in enumerate(image):
                s, e = p[i], p[j]
                n = (s + e) / 2 - o
                ts = np.linspace(0.14, 0.86, 30)
                a.path([(1 - x) ** 2 * s + 2 * x * (1 - x) * ((s + e) / 2 + 0.7 * n) + x ** 2 * e for x in ts],
                       color="accent", width=style.VECTOR, arrow="->", smooth=True)
        else:
            a.path([o + (0, 1.5), o - (0, 1.0)], color="accent", width=style.CTRL, dash="dashed")
            s, e = p[1] + (0.12, -0.22), p[2] + (-0.12, -0.22)
            a.path([s, e], color="accent", width=style.VECTOR, arrow="<->")
        for x, s in ((4.4, 1), (7.4, sign)):
            a.path([(x - 1.1, y), (x + 1.1, y)], color="light", width=style.VECTOR)
            a.point((x, y), color="ink", r=1.5)
            a.arrow((x, y + 0.22), (x + 0.8, y + 0.22), color="muted")
            a.arrow((x, y - 0.22), (x + 0.8 * s, y - 0.22), color="accent", width=style.CURVE)
            a.label((x + 0.8, y + 0.24), "v", pos="above", size="footnotesize", color="muted")
            a.label((x + 0.8 * s, y - 0.24), name + "v", pos="below", size="footnotesize", color="accent")
        c = np.array([10.7, y - 0.1])
        a.circle(c, 1.025, color="light", width=style.VECTOR)
        a.point(c, color="ink", r=1.5)
        a.arrow(c, c + v, color="muted")
        a.arrow(c, c + g @ v, color="accent", width=style.CURVE)
        a.label(c + 1.25 * v, "v", pos="center", size="footnotesize", color="muted")
        a.label(c + 1.3 * (g @ v), name + "v", pos="center", size="footnotesize", color="accent")
