"""G7, Chapter 10, fig:grsm-opening. Four lines in space and the two lines that meet all of them.

The lines are those of ex:grsm-golden for the matrix A with the rows (1, 1) and (1, 0), after a projective map of P^3.
The program checks that the matrix of the map is invertible and that each transversal meets each of the four lines.
"""

import numpy as np

from mhb.figlib import figure, style

PHI = (1 + 5 ** 0.5) / 2
A = np.array([[1.0, 1.0], [1.0, 0.0]])
EIG = [(PHI, np.array([PHI, 1.0])), (1 - PHI, np.array([1 - PHI, 1.0]))]
for lam, a in EIG:
    assert np.allclose(A @ a, lam * a)
half = lambda deg: np.array([np.cos(np.radians(deg) / 2), np.sin(np.radians(deg) / 2)])


def frame(p, q, r, dp, dq, dr):
    """The matrix that sends the points p, q, r of the projective line to the angles dp, dq, dr."""
    c = np.linalg.solve(np.column_stack([p, q]), r)
    d = np.linalg.solve(np.column_stack([half(dp), half(dq)]), half(dr))
    source = np.column_stack([c[0] * np.array(p), c[1] * np.array(q)])
    return np.column_stack([d[0] * half(dp), d[1] * half(dq)]) @ np.linalg.inv(source)


MS = frame((0, 1), (1, 0), (1, 1), 0, 150, 300)                       # the angles of L1, L2, L3
MA = frame(EIG[0][1], EIG[1][1], (1, 0), 30, 270, 240)               # the angles of the two transversals


def image(u, v):
    """The point of space to which the projective map sends [u : v]."""
    s = MAP @ np.concatenate([u, v])
    return s[:3] / s[3]


MIX = np.array([[1, 0, 0, -1], [0, 1, 1, 0], [0, 0.75, -0.75, 0], [1, 0, 0, 1.0]])
MAP = MIX @ np.kron(MS, MA)
assert abs(np.linalg.det(MAP)) > 1e-6
O, E0, E1 = np.zeros(2), np.array([1.0, 0.0]), np.array([0.0, 1.0])
FOUR = [lambda b: image(O, b), lambda a: image(a, O), lambda a: image(a, a), lambda b: image(A @ b, b)]
MEET = [[f(a) for f in FOUR] for _, a in EIG]                         # the points of T_a on L1, L2, L3, L4
on = lambda p, a, b: np.linalg.norm(np.cross(p - a, b - a)) < 1e-9
for P in MEET:
    assert all(on(p, P[0], P[1]) for p in P)
for i, f in enumerate(FOUR):
    assert all(on(f(e), MEET[0][i], MEET[1][i]) for e in (E0, E1, E0 + 2 * E1))

ALT = ("Four thin straight lines in space, no two of which meet. Two thick coloured lines cross all four of them, and the "
       "eight common points are marked with dots. Where two lines cross only in the picture, the nearer one has a white "
       "border.")


def longer(p, q, r):
    """The segment p q, made longer by the length r at both ends."""
    e = (q - p) / np.linalg.norm(q - p)
    return p - r * e, q + r * e


def way(cv, a, b):
    """The direction of the drawn segment a b, in degrees."""
    x, y = cv.camera.project(b) - cv.camera.project(a)
    return float(np.degrees(np.arctan2(y, x)))


def bridge(cv, one, two, color, width):
    """At the place where two lines cross in the picture and not in space, the nearer line gets a white border."""
    (a, b), (c, d) = one, two
    A, B, C, D = (cv.camera.project(q) for q in (a, b, c, d))
    s, t = np.linalg.solve(np.column_stack([B - A, C - D]), C - A)
    p, q = a + s * (b - a), c + t * (d - c)
    front, u = (p, b - a) if cv.camera.depth(p) > cv.camera.depth(q) else (q, d - c)
    u = u / np.linalg.norm(cv.camera.project(u) - cv.camera.project(0 * u))
    assert np.linalg.norm(p - q) > 0.2
    near = 20 * np.asarray(cv.camera.eye, float)
    cv.segment3(front - 0.1 * u + near, front + 0.1 * u + near, color="white", width=width + 4)
    cv.segment3(front - 0.13 * u + 1.2 * near, front + 0.13 * u + 1.2 * near, color=color, width=width)


@figure("g7-grsm-opening", size=(3.75, 2.7), view=(240, 24), alt=ALT)
def opening(cv):
    eye = np.asarray(cv.camera.eye, float)
    thin = []
    for i in range(4):
        a, b = longer(MEET[0][i], MEET[1][i], 0.55)
        cv.segment3(a, b, color="ink", width=style.VECTOR)
        thin.append((a, b))
        a, b = sorted((a, b), key=lambda q: cv.camera.project(q)[1])
        cv.label(b, f"L_{i + 1}", pos=way(cv, a, b), gap=3)
    thick = []
    for P in MEET:
        ends = sorted(P, key=lambda p: p[2])
        a, b = longer(ends[0], ends[-1], 0.4)
        cv.segment3(a + 6 * eye, b + 6 * eye, color="accent", width=1.8)
        thick.append((a, b))
        for p in P:
            cv.point(p + 9 * eye, color="ink", r=2.1)
    bridge(cv, thin[0], thin[2], "ink", style.VECTOR)
    bridge(cv, *thick, "accent", 1.8)
