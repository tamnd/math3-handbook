"""G16, Chapter 3, fig:hflw-rigid-body. The orbits of Euler's equations on a sphere for the moments 1, 2, 3.

On the unit sphere H = 1/2 - y^2/4 - z^2/3 = 1/6 + x^2/3 + y^2/12. The curves are the levels of H. The program asserts
that H is constant on them, that the field grad H x eta is tangent to them, and that the level 1/4 is two great circles.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EL, AZ = math.radians(34), math.radians(40)
VIEW = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
RIGHT = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
UP = np.cross(VIEW, RIGHT)
S = np.linspace(0, 2 * math.pi, 481)


def H(u):
    return (u[0] ** 2 + u[1] ** 2 / 2 + u[2] ** 2 / 3) / 2


def X(u):
    return np.cross([u[0], u[1] / 2, u[2] / 3], u)


def flat(p):
    return np.array([RIGHT @ p, UP @ p]).T


def around1(k, sign):
    y, z = math.sqrt(k) * np.cos(S), math.sqrt(3 * k / 4) * np.sin(S)
    return np.array([sign * np.sqrt(1 - y ** 2 - z ** 2), y, z])


def around3(k, sign):
    x, y = math.sqrt(k / 4) * np.cos(S), math.sqrt(k) * np.sin(S)
    return np.array([x, y, sign * np.sqrt(1 - x ** 2 - y ** 2)])


def great(sign):
    return np.array([np.cos(S) / 2, np.sin(S), sign * math.sqrt(3) / 2 * np.cos(S)])


FAMILIES = ((around1, "series1", (0.15, 0.42, 0.78)), (around3, "series2", (0.22, 0.5, 0.8)))
CURVES = [(f(k, s), col) for f, col, ks in FAMILIES for k in ks for s in (1, -1)]
for p, _ in CURVES + [(great(1), ""), (great(-1), "")]:
    assert np.allclose(np.sum(p ** 2, axis=0), 1) and np.allclose(H(p), H(p)[0], atol=1e-12)
    for i in (40, 100, 200, 300):
        d = p[:, i + 1] - p[:, i - 1]
        v = X(p[:, i])
        if np.linalg.norm(v) > 1e-3:
            assert np.linalg.norm(np.cross(d, v)) < 2e-3 * np.linalg.norm(d) * np.linalg.norm(v)
assert np.allclose(H(great(1)), 0.25) and np.allclose(H(great(-1)), 0.25)
E1, E2, E3 = np.eye(3)
assert math.isclose(H(E1), 1 / 2) and math.isclose(H(E2), 1 / 4) and math.isclose(H(E3), 1 / 6)
assert all(VIEW @ e > 0 for e in (E1, E2, E3))

ALT = ("A sphere. Two thick black great circles cross at a point labeled r e2 on the right side. Three blue "
       "curves lie around the point r e1 on the lower left, and three orange curves around the point r e3 near "
       "the top. Short blue arcs at the right edge and orange arcs at the bottom belong to the curves around the "
       "opposite points. Arrowheads show the directions. Thin dashed gray curves are on the back.")


def pieces(p):
    keep = VIEW @ p > 0
    out = []
    i = 0
    n = len(keep)
    while i < n:
        j = i
        while j < n and keep[j] == keep[i]:
            j += 1
        out.append((bool(keep[i]), p[:, i:min(j + 1, n)]))
        i = j
    return out


@figure("g16-hflw-rigid-body", size=(3.2, 3.0), alt=ALT)
def rigid(c):
    every = CURVES + [(great(1), "ink"), (great(-1), "ink")]
    for p, _ in every:
        for vis, q in pieces(p):
            if not vis and q.shape[1] > 1:
                c.path(flat(q), color="muted", width=0.4, dash="dashed")
    c.circle((0, 0), 1, color="ink", width=style.VECTOR)
    for p, col in every:
        for vis, q in pieces(p):
            if vis and q.shape[1] > 1:
                c.path(flat(q), color=col, width=1.5 if col == "ink" else 1.0)
    for p, col in every:
        best = None
        for i in range(8, 473):
            w = p[:, i]
            if VIEW @ w > 0.25 and (col != "ink" or abs(abs(w[1]) - 0.55) < 0.01):
                score = VIEW @ w if col != "ink" else -abs(abs(w[1]) - 0.55)
                if best is None or score > best[0]:
                    best = (score, i)
        if best:
            i = best[1]
            q = p[:, i - 5:i + 6]
            if X(p[:, i]) @ (p[:, i + 1] - p[:, i - 1]) < 0:
                q = q[:, ::-1]
            c.path(flat(q), color=col, width=1.5 if col == "ink" else 1.0, arrow="->")
    for e, i, pos in ((E1, 1, "left"), (E2, 2, "left"), (E3, 3, "below")):
        c.point(flat(e), rf"r\mathbf{{e}}_{i}", pos=pos, size="footnotesize", r=2.2)
