"""G7, Chapter 10, fig:grsm-ruling. Three skew lines on a quadric, a fourth line, and the two transversals.

The lines are those of ex:grsm-golden after a projective map that sends the quadric u0 v1 = u1 v0 to
x^2 + y^2 = z^2 + w^2. The program checks that L1, L2, L3 and the two transversals lie on the surface, that L4 meets it in
exactly two points, and that each transversal meets the four lines.
"""

import numpy as np

from mhb.figlib import figure, style, tint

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


MS = frame((0, 1), (1, 0), (1, 1), 0, 130, 210)                       # the angles of L1, L2, L3
MA = frame(EIG[0][1], EIG[1][1], (1, 0), 120, 90, 15)                # the angles of the two transversals


def image(u, v):
    """The point of space to which the projective map sends [u : v]."""
    s = np.kron(MS, MA) @ np.concatenate([u, v])                      # coordinates c c', c s', s c', s s'
    x, y, z, w = s[0] - s[3], s[2] + s[1], s[1] - s[2], s[0] + s[3]
    return np.array([x, y, z]) / w


O, E0, E1 = np.zeros(2), np.array([1.0, 0.0]), np.array([0.0, 1.0])
THREE = [lambda b: image(O, b), lambda a: image(a, O), lambda a: image(a, a)]
FOUR = THREE + [lambda b: image(A @ b, b)]
form = lambda p: p[0] ** 2 + p[1] ** 2 - p[2] ** 2 - 1
for f in THREE:
    assert all(abs(form(f(np.array([np.cos(t), np.sin(t)])))) < 1e-6 for t in np.linspace(0.1, 3.0, 7))
MEET = []                                                             # the points of T_a on L1, L2, L3, L4
for lam, a in EIG:
    P = [f(a) for f in FOUR]
    assert all(abs(form(p)) < 1e-9 for p in P)
    assert all(np.linalg.norm(np.cross(p - P[0], P[1] - P[0])) < 1e-9 for p in P)
    MEET.append(P)
c, d = MEET[0][3], MEET[1][3]                                         # L4 and the surface: a polynomial of degree 2
q = np.polyfit([0, 1, 2], [form(c + t * (d - c)) for t in (0, 1, 2)], 2)
assert abs(q[0]) > 1e-3 and np.allclose(sorted(np.roots(q)), [0, 1])
H = 1.9
assert max(abs(p[2]) for P in MEET for p in P) < H


def cut(p, q, h=H):
    """The part of the line p q between the heights -h and h."""
    e = (q - p) / (q - p)[2]
    return p + (-h - p[2]) * e, p + (h - p[2]) * e


def rule(psi, z):
    return np.array([np.cos(psi) + z * np.sin(psi), np.sin(psi) - z * np.cos(psi), z])


ALT = ("A surface with the shape of a cooling tower, covered by pale straight lines of one family. Three thick dark lines "
       "of the other family lie on it. A fourth dark line runs through the inside and cuts the surface in two marked "
       "points. Through each of them goes a coloured line on the surface that crosses all four dark lines.")


def way(cv, a, b):
    """The direction of the drawn segment a b, in degrees."""
    x, y = cv.camera.project(b) - cv.camera.project(a)
    return float(np.degrees(np.arctan2(y, x)))


@figure("g7-grsm-ruling", size=(3.7, 3.0), view=(75, 24), alt=ALT)
def ruling(cv):
    eye = np.asarray(cv.camera.eye, float)
    side = lambda p: (p * [1, 1, -1]) @ eye                           # positive on the outer side that faces us
    for psi in np.linspace(0, 2 * np.pi, 30, endpoint=False):
        p0, p1 = rule(psi, -H), rule(psi, H)
        f0, f1 = side(p0), side(p1)
        k = [0.0, 1.0] if f0 * f1 >= 0 else [0.0, f0 / (f0 - f1), 1.0]
        for u0, u1 in zip(k, k[1:]):
            seen = side(p0 + (u0 + u1) / 2 * (p1 - p0)) > 0
            cv.segment3(p0 + u0 * (p1 - p0) - 9 * eye, p0 + u1 * (p1 - p0) - 9 * eye,
                        color=tint("accent", 0.55 if seen else 0.82), width=0.45)
    for z in (-H, H):
        t = np.linspace(0, 2 * np.pi, 73)
        ring = np.array([np.hypot(1, z) * np.cos(t), np.hypot(1, z) * np.sin(t), z + 0 * t]).T
        for a, b in zip(ring, ring[1:]):
            cv.segment3(a - 8 * eye, b - 8 * eye, color="muted", width=style.CONSTR)
    for i in range(4):
        a, b = cut(MEET[0][i], MEET[1][i], H + 0.25 if i < 3 else H + 0.45)
        cv.segment3(a, b, color="ink", width=1.0)
        cv.label(b, f"L_{i + 1}", pos=way(cv, a, b), gap=3)
    for P in MEET:
        a, b = cut(P[0], P[1], H + 0.15)
        cv.segment3(a + 4 * eye, b + 4 * eye, color="accent", width=1.7)
        cv.point(P[3], color="ink", r=2.2)
