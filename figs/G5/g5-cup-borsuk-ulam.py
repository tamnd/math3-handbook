"""G5, Chapter 10, fig:cup-borsuk-ulam. Two odd functions on the sphere and a common zero.

For f : S^2 -> R^2 the difference g(p) = f(p) - f(-p) is odd. The picture uses g1 = x + 0.9 y z^2 (blue) and
g2 = y - 0.7 z + 0.6 x^3 (orange). The zero curves are traced by marching squares on the grid
(cos t, sin t cos s, sin t sin s), whose poles (+-1, 0, 0) lie off both curves, and the squares are chained into
closed polylines through the grid edges they cross. The common zeros are refined by Newton's method in the tangent
plane. The view is orthographic from slightly below, the front parts are solid and the back parts dashed. The point x is the common zero
in front; -x is behind and drawn hollow. On the right the arrow f goes to a square of R^2 with the point
f(x) = f(-x). The program checks that both functions are odd, that the poles of the grid are off the curves, and that
the common zeros form antipodal pairs.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def g1(p):
    return p[..., 0] + 0.9 * p[..., 1] * p[..., 2] ** 2


def g2(p):
    return p[..., 1] - 0.7 * p[..., 2] + 0.6 * p[..., 0] ** 3


rng = np.random.default_rng(3)
Q = rng.normal(size=(200, 3))
for g in (g1, g2):
    assert np.allclose(g(-Q), -g(Q))
    assert abs(g(np.array([1.0, 0, 0]))) > 0.5 and abs(g(np.array([-1.0, 0, 0]))) > 0.5

NT, NS = 180, 360
TT = np.linspace(0, math.pi, NT + 1)
SS = np.linspace(0, 2 * math.pi, NS + 1)[:-1]


def sph(t, s):
    return np.stack(np.broadcast_arrays(np.cos(t), np.sin(t) * np.cos(s), np.sin(t) * np.sin(s)), axis=-1)


GRID = sph(TT[:, None], SS[None, :])


def contour(g):
    v = g(GRID)

    def cut(a, b):
        (i, j), (k, m) = a, b
        va, vb = v[i, j % NS], v[k, m % NS]
        if (va > 0) == (vb > 0):
            return None
        lam = va / (va - vb)
        p = (1 - lam) * GRID[i, j % NS] + lam * GRID[k, m % NS]
        return p / np.linalg.norm(p)

    nbr, pts = {}, {}
    for i in range(NT):
        for j in range(NS):
            corners = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            es = []
            for a in range(4):
                e = tuple(sorted([(corners[a][0], corners[a][1] % NS), (corners[(a + 1) % 4][0],
                                                                       corners[(a + 1) % 4][1] % NS)]))
                p = cut(corners[a], corners[(a + 1) % 4])
                if p is not None:
                    pts[e] = p
                    es.append(e)
            for a in range(0, len(es) - 1, 2):
                nbr.setdefault(es[a], []).append(es[a + 1])
                nbr.setdefault(es[a + 1], []).append(es[a])
    assert all(len(n) == 2 for n in nbr.values())
    seen, loops = set(), []
    for e0 in nbr:
        if e0 in seen:
            continue
        loop, prev, cur = [e0], None, e0
        seen.add(e0)
        while True:
            nxt = [e for e in nbr[cur] if e != prev][0] if prev is not None else nbr[cur][0]
            if nxt == e0:
                break
            loop.append(nxt)
            seen.add(nxt)
            prev, cur = cur, nxt
        loops.append(np.array([pts[e] for e in loop + [e0]]))
    return loops


C1, C2 = contour(g1), contour(g2)


def newton(p):
    for _ in range(40):
        h = 1e-7
        tb = np.linalg.svd(p[None, :])[2][1:]
        J = np.array([[(g(p + h * b) - g(p - h * b)) / (2 * h) for b in tb] for g in (g1, g2)])
        step = np.linalg.solve(J, -np.array([g1(p), g2(p)]))
        p = p + tb.T @ step
        p = p / np.linalg.norm(p)
    return p


ZEROS = []
for loop in C1:
    val = g2(loop)
    for k in np.nonzero(np.sign(val[:-1]) != np.sign(val[1:]))[0]:
        z = newton(loop[k])
        assert abs(g1(z)) < 1e-10 and abs(g2(z)) < 1e-10
        if all(np.linalg.norm(z - w) > 1e-6 for w in ZEROS):
            ZEROS.append(z)
assert len(ZEROS) >= 2 and len(ZEROS) % 2 == 0
for z in ZEROS:
    assert min(np.linalg.norm(z + w) for w in ZEROS) < 1e-6

AZ, EL = math.radians(25), math.radians(-30)
RIGHT = np.array([math.cos(AZ), math.sin(AZ), 0])
TOWARD = np.array([math.sin(AZ) * math.cos(EL), -math.cos(AZ) * math.cos(EL), math.sin(EL)])
UP = np.cross(TOWARD, RIGHT)
assert UP[2] > 0 and TOWARD[2] < 0
X = max(ZEROS, key=lambda z: z @ TOWARD)
assert X @ TOWARD > 0.2


def proj(p):
    return np.stack([p @ RIGHT, p @ UP], axis=-1)


def runs(c):
    vis = c @ TOWARD > 0
    out, start = [], 0
    for k in range(1, len(c) + 1):
        if k == len(c) or vis[k] != vis[start]:
            out.append((proj(c[start:min(k + 1, len(c))]), bool(vis[start])))
            start = k
    return out


ALT = ("A sphere with a blue curve and an orange curve on it, each symmetric under the antipodal map. They meet at "
       "a point x in front and at the opposite point minus x behind. An arrow f leads to a square of the plane, "
       "where both points go to the same point f of x equals f of minus x.")


@figure("g5-cup-borsuk-ulam", size=(FULL * 0.8, FULL * 0.8 * 2.4 / 5.0), alt=ALT)
def plot(ax):
    ax.circle((0, 0), 1.0, color="ink", width=0.9)
    for loops, col in ((C1, "series1"), (C2, "series2")):
        for loop in loops:
            for run, on in runs(loop):
                ax.path(run, color=col, width=1.3 if on else 0.7, dash="solid" if on else "dashed")
    ax.point(proj(X), r=2.0)
    ax.label(proj(X), "x", pos="right", halo=True)
    ax.point(proj(-X), r=2.0, hollow=True)
    ax.label(proj(-X), "-x", pos="above left")
    ax.arrow((1.25, 0.15), (2.15, 0.15), label="f", pos="above")
    sq = np.array([(2.4, -0.75), (3.75, -0.75), (3.75, 0.75), (2.4, 0.75)])
    ax.region(sq, color="series1", k=0.92, edge="ink", width=0.8)
    ax.point((3.1, 0.05), r=2.0)
    ax.label((3.1, 0.05), "f(x) = f(-x)", pos="below", size="footnotesize")
    ax.view(-1.15, 3.85, -1.2, 1.2)
