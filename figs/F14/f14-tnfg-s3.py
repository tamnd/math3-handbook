"""F14, Chapter 10, fig:tnfg-s3. The six solutions of the equations of a tensor automorphism for S_3.

The program computes the matrices of the six elements on the plane V, checks that each one solves the equations, and
finds the points from the matrix entries.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

z = np.exp(2j * np.pi / 3)
c, t = np.diag([z, z.conjugate()]), np.array([[0, 1], [1, 0]], complex)
ELEMENTS = {"1": np.eye(2), "c": c, "c^2": c @ c, "t": t, "ct": c @ t, "c^2 t": c @ c @ t}
for name, m in ELEMENTS.items():
    (p, q), (r, s) = m
    b = -1 if "t" in name else 1
    left = [p * s + q * r, p * s - q * r, s * s, p * p, q * q, r * r, q * s, p * r]
    assert np.allclose(left, [1, b, p, s, r, q, 0, 0])
LEFT = {n: m[0][0] for n, m in ELEMENTS.items() if "t" not in n}
RIGHT = {n: m[0][1] for n, m in ELEMENTS.items() if "t" in n}
assert np.allclose(list(LEFT.values()), [1, z, z * z]) and np.allclose(list(RIGHT.values()), [1, z, z * z])

ALT = ("Two unit circles, each with a horizontal and a vertical axis and three marked points at the angles 0, 120 and 240 "
       "degrees. Left: the circle of p, for q = r = 0 and b = 1. The points are 1, c and c squared. Right: the circle of "
       "q, for p = s = 0 and b = -1. The points are t, ct and c squared t.")


@figure("f14-tnfg-s3", size=(FULL, 2.1), alt=ALT)
def six_points(a):
    for x, pts, name, note in ((0.0, LEFT, "p", "q = r = 0, \\quad b = 1"), (4.6, RIGHT, "q", "p = s = 0, \\quad b = -1")):
        a.path([(x - 1.35, 0), (x + 1.55, 0)], color="muted", width=style.CONSTR, arrow="->")
        a.path([(x, -1.25), (x, 1.4)], color="muted", width=style.CONSTR, arrow="->")
        a.circle((x, 0), 1.0, color="ink", width=style.VECTOR)
        a.label((x + 1.55, 0), name, pos="right", size="small", color="muted")
        for tex, v in pts.items():
            a.point((x + v.real, v.imag), color="accent", r=2.6)
            u = 1.32 * v if abs(v - 1) > 0.1 else 1.2 * np.exp(0.2j)
            a.label((x + u.real, u.imag), tex, pos="center", size="small", color="accent")
        a.label((x, -1.6), note, pos="center", size="small")
