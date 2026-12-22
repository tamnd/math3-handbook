"""G7, Chapter 10, fig:grsm-three-lines. The surface x y z = w^3 with its three lines, and a line outside the plane w = 0.

The four coordinate points are the corners of a regular tetrahedron, so the plane w = 0 is the floor. The program checks
that the drawn points lie on the surface, that the three sides of the floor triangle lie in it, and that the other line
has only finitely many points on it.
"""

import numpy as np

from mhb.figlib import figure, tint

T = [np.radians(a) for a in (200, 320, 80)]
E = [np.array([np.cos(t), np.sin(t), 0.0]) for t in T] + [np.array([0.0, 0.0, 2 ** 0.5])]
bary = lambda c: sum(v * e for v, e in zip(c, E)) / sum(c)
F = lambda c: c[0] * c[1] * c[2] - c[3] ** 3
dome = lambda x, y, z: np.array([x, y, z, (max(x, 0) * max(y, 0) * max(z, 0)) ** (1 / 3)])
N = 18
GRID = {(i, j): dome(i / N, j / N, (N - i - j) / N) for i in range(N + 1) for j in range(N + 1 - i)}
assert all(abs(F(c)) < 1e-12 for c in GRID.values())
for i in range(3):                                          # the side with x_i = w = 0
    for t in np.linspace(-2, 3, 9):
        c = np.zeros(4)
        c[(i + 1) % 3], c[(i + 2) % 3] = t, 1 - t
        assert F(c) == 0
C0 = dome(0.27, 0.45, 0.28)
D = np.array([0.12, -0.30, 0.18, 0.55])                    # the other line: C0 + t D
poly = np.polyfit(range(4), [F(C0 + t * D) for t in range(4)], 3)
assert abs(poly[0]) > 1e-6                                  # a polynomial of degree 3 that is not 0

ALT = ("A triangle lies in a floor plane, and its three sides are drawn as long thick lines. A smooth dome rises above the "
       "triangle and has the three sides as its edge. The side behind the dome is dashed. A thin dark line comes from above and goes through the dome in a "
       "marked point.")


@figure("g7-grsm-three-lines", size=(3.3, 2.35), view=(-48, 33), alt=ALT)
def three_lines(cv):
    eye = np.asarray(cv.camera.eye, float)
    cv.polygon3([(-1.5, -1.3, 0), (1.5, -1.3, 0), (1.5, 1.6, 0), (-1.5, 1.6, 0)], fill="light", k=0.62,
                opacity=1.0, edge="muted")
    P = {k: bary(c) for k, c in GRID.items()}
    light = np.array([-0.5, -0.45, 0.75])
    light /= np.linalg.norm(light)
    for i in range(N):
        for j in range(N - i):
            for tri in ([(i, j), (i + 1, j), (i, j + 1)], [(i + 1, j), (i + 1, j + 1), (i, j + 1)]):
                if tri[1] in P and tri[2] in P:
                    a, b, c = (P[k] for k in tri)
                    n = np.cross(b - a, c - a)
                    n = n / np.linalg.norm(n) * np.sign(n[2] or 1)
                    cv.polygon3([a + 2 * eye, b + 2 * eye, c + 2 * eye], fill="accent", k=0.9 - 0.45 * (1 - max(0, n @ light)),
                                opacity=1.0, edge=None)
    for i in range(3):
        a, b = E[(i + 1) % 3], E[(i + 2) % 3]
        if (a + b) @ eye > -0.5:
            cv.segment3(a - 0.28 * (b - a) + 3 * eye, b + 0.28 * (b - a) + 3 * eye, color="accent", width=1.8)
        else:                                               # the side behind the dome
            for u, v in ((-0.28, 0.0), (1.0, 1.28)):
                cv.segment3(a + u * (b - a) + 3 * eye, a + v * (b - a) + 3 * eye, color="accent", width=1.8)
            cv.segment3(a + 4 * eye, b + 4 * eye, color=tint("accent", 0.25), width=0.9, dash="dashed")
    p = bary(C0)
    d = bary(C0 + 0.35 * D) - p
    d /= np.linalg.norm(d)
    cv.segment3(p + 5 * eye, p + 1.15 * d + 5 * eye, color="ink", width=1.0)
    cv.point(p + 5 * eye, color="ink", r=2.0)
    cv.label((1.5, 1.6, 0), "w = 0", pos="right")
