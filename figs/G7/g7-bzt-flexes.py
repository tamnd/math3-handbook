"""G7, Chapter 7, fig:bzt-flexes. The quartic (x^2 + 4y^2 - 4)(4x^2 + y^2 - 4) = -1/2 and its 24 flexes.

The form and its Hessian are polynomials in u = x^2, v = y^2, w = z^2, a conic and a cubic. Both are symmetric in u and
v, so s = u + v is a root of 4000 s^3 - 19800 s^2 + 33180 s - 18249. The six solutions (u, v, 1) are different and have
u v != 0, so each gives four flexes [+-x : +-y : 1]. The quartic is smooth: a singular point would be a singular point of
the conic or a double zero of the conic on a line u = 0, v = 0 or w = 0. Since 6 * 4 = 24 = 3d(d - 2) for d = 4, each
flex counts once.
"""

import numpy as np

from mhb.figlib import FULL, figure, style


def conic(u, v):
    return (u + 4 * v - 4) * (4 * u + v - 4) + 0.5


def hessian(u, v):
    """The determinant of the second derivatives of 4x^4 + 17x^2y^2 + 4y^4 - 20x^2z^2 - 20y^2z^2 + 16.5z^4 at z = 1."""
    fu, fv, fw = 8 * u + 17 * v - 20, 17 * u + 8 * v - 20, 33 - 20 * u - 20 * v
    a, b, c = 2 * fu + 32 * u, 2 * fv + 32 * v, 2 * fw + 132
    p, q, r = 68**2 * u * v, 80**2 * u, 80**2 * v          # the squares of the entries xy, xz, yz
    return a * b * c + 2 * 68 * 80 * 80 * u * v - a * r - b * q - c * p


Q = np.array([[8, 17, -20], [17, 8, -20], [-20, -20, 33]])                    # twice the matrix of the conic
assert all(Q[i, i] for i in range(3)) and abs(np.linalg.det(Q)) > 1
assert all(Q[i, i] * Q[j, j] != Q[i, j]**2 for i, j in ((0, 1), (0, 2), (1, 2)))
SOL = []
for s in np.roots([4000, -19800, 33180, -18249]):
    p = -(4 * s * s - 20 * s + 16.5) / 9
    r = np.sqrt(complex(s * s - 4 * p))
    SOL += [((s + r) / 2, (s - r) / 2), ((s - r) / 2, (s + r) / 2)]
for u, v in SOL:
    assert abs(conic(u, v)) < 1e-9 and abs(hessian(u, v)) < 1e-5 and abs(u * v) > 0.05
assert min(abs(p[0] - q[0]) for i, p in enumerate(SOL) for q in SOL[:i]) > 0.2
REAL = [(u.real, v.real) for u, v in SOL if abs(u.imag) + abs(v.imag) < 1e-9 and u.real > 0 and v.real > 0]
assert len(REAL) == 2 and len(SOL) * 4 == 24 == 3 * 4 * (4 - 2)

# In polar coordinates x^2 + y^2 = q the equation is (a q - 4)(b q - 4) = -1/2.
def ovals():
    th = np.linspace(0, np.pi, 40001) + np.pi / 4
    a, b = np.cos(th)**2 + 4 * np.sin(th)**2, 4 * np.cos(th)**2 + np.sin(th)**2
    disc = 16 * (a - b)**2 - 2 * a * b
    ok = disc >= 0
    out = []
    for run in np.split(np.arange(len(th)), np.flatnonzero(np.diff(ok.astype(int))) + 1):
        if ok[run[0]]:
            t, m, d = th[run], 4 * (a + b)[run], np.sqrt(disc[run])
            pick = (1 - np.cos(np.linspace(0, np.pi, 70))) / 2 * (len(run) - 1)
            pick = np.unique(np.round(pick).astype(int))
            r = [np.sqrt((m + e * d) / (2 * (a * b)[run]))[pick] for e in (1, -1)]
            pts = [np.column_stack([k * np.cos(t[pick]), k * np.sin(t[pick])]) for k in r]
            pts = np.vstack([pts[0], pts[1][::-1]])
            assert np.allclose(conic(*(pts**2).T), 0, atol=1e-9)
            out.append(pts)
    return out


ALT = ("Left: four ovals, one on each side of the origin, each with a dent on its inner side and two marked flexes. Right: "
       "the plane of complex numbers with six dots. Two filled dots lie on the real axis, and four hollow dots lie "
       "above and below it.")


@figure("g7-bzt-flexes", size=(FULL * 0.92, 2.3), panels=2, share=False, alt=ALT)
def flexes(left, right):
    left.view(-2.3, 2.3, -2.3, 2.3)
    half = ovals()
    for pts in half:
        for s in (1, -1):
            left.path(s * pts, color="accent", width=style.CURVE, closed=True)
    for u, v in REAL:
        for sx in (1, -1):
            for sy in (1, -1):
                left.point((sx * u**0.5, sy * v**0.5), color="ink")
    right.view(-0.45, 2.1, -1.25, 1.35)
    right.axes(-0.2, 1.8, -1.05, 1.05, xlabel=r"\operatorname{Re} x^2", ylabel=r"\operatorname{Im} x^2",
               xticks=[1], yticks=[-1, 1], zero="", over=0.1)
    for u, _ in SOL:
        real = abs(u.imag) < 1e-9
        right.point((u.real, u.imag), color="ink", hollow=not real, r=2.0)
