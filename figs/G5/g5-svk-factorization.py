"""G5, Chapter 3, fig:svk-factorization. A loop in U and V cut into pieces, each in one set.

U and V are the open discs of radius 1.3 with the centres (-0.8, 0) and (0.8, 0); U and V meet in a lens around the
y-axis. The basepoint x_0 = (0, -0.8) is in the lens. The loop f is drawn as four smooth pieces (Catmull-Rom splines
through chosen points): the first and third pieces run out to the left, in U, and the second and fourth run out to the
right, in V. The pieces meet at the points f(s_1), f(s_2), f(s_3) on the y-axis, in the lens. The dashed paths g_i
are arcs in the lens from x_0 to f(s_i). The program samples every piece and every dashed path and checks that each
piece lies in its set, that each dashed path lies in the lens, and that the pieces join up into one loop at x_0.
"""

import numpy as np

from mhb.figlib import FULL, figure

CU, CV, RAD = np.array([-0.8, 0.0]), np.array([0.8, 0.0]), 1.3
X0 = np.array([0.0, -0.8])
F = [np.array([0.0, -0.3]), np.array([0.0, 0.18]), np.array([0.0, 0.72])]   # f(s_1), f(s_2), f(s_3)


def inU(p):
    return np.linalg.norm(p - CU) < RAD


def inV(p):
    return np.linalg.norm(p - CV) < RAD


def spline(pts, n=24):
    """The Catmull-Rom spline through pts, with the end tangents taken from the ends."""
    P = [np.asarray(p, float) for p in pts]
    P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=(i == len(P) - 3)):
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    return np.array(out)


PIECES = [
    ("U", spline([X0, (-0.55, -0.95), (-1.5, -0.6), (-1.1, -0.25), F[0]])),
    ("V", spline([F[0], (0.6, -0.45), (1.05, -0.1), (0.6, 0.18), F[1]])),
    ("U", spline([F[1], (-0.7, 0.3), (-1.55, 0.55), (-0.8, 0.95), F[2]])),
    ("V", spline([F[2], (0.6, 0.98), (1.7, 0.5), (1.55, -0.6), (0.6, -0.97), X0])),
]
for name, pts in PIECES:
    assert all((inU if name == "U" else inV)(p) for p in pts), name
starts = [pts[0] for _, pts in PIECES]
ends = [pts[-1] for _, pts in PIECES]
assert np.allclose(starts[0], X0) and np.allclose(ends[-1], X0)
for i in range(3):
    assert np.allclose(ends[i], F[i]) and np.allclose(starts[i + 1], F[i])


def g_path(i):
    """The dashed path g_i from x_0 to f(s_i), bent to the side so that the three do not overlap."""
    side = (-1) ** i * (0.12 + 0.07 * i)
    return spline([X0, (side, (X0[1] + F[i][1]) / 2), F[i]], n=20)


for i in range(3):
    assert all(inU(p) and inV(p) for p in g_path(i))

ALT = ("Two overlapping discs, U on the left and V on the right. A point x "
       "zero lies low in the common part. A closed curve starts at x zero, makes a loop out to the left, comes back "
       "to the middle, loops to the right, back to the middle, to the left again, and finally makes a big loop on "
       "the right back to x zero. Three points where the curve crosses the middle are marked f of s one, two and "
       "three, and dashed paths in the common part join x zero to each of them.")


@figure("g5-svk-factorization", size=(FULL * 0.7, 2.2), alt=ALT)
def plot(c):
    t = np.linspace(0, 2 * np.pi, 145)[:-1]
    for C in (CU, CV):
        c.region(np.stack([C[0] + RAD * np.cos(t), C[1] + RAD * np.sin(t)], axis=1), color="accent", k=0.92)
        c.circle(C, RAD, color="muted", width=0.6)
    c.label(CU + RAD * np.array((-0.7071, 0.7071)), "U", pos="above left")
    c.label(CV + RAD * np.array((0.7071, 0.7071)), "V", pos="above right")
    for name, pts in PIECES:
        c.curve(pts, color="accent" if name == "U" else "ink", width=1.2)
        k = len(pts) // 2
        c.arrow(pts[k], pts[k + 1], color="accent" if name == "U" else "ink", width=1.2)
    for i in range(3):
        c.path(g_path(i), color="muted", width=0.7, dash="dashed")
        c.point(F[i], f"f(s_{i + 1})", pos=("above right", "below left", "right")[i], r=1.8, size="footnotesize", halo=True)
    c.point(X0, "x_0", pos="below", r=1.8, size="footnotesize", halo=True)
