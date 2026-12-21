"""G4, Chapter 8, fig:dfm-pendulum.

Two panels. (a) The phase plane of the pendulum, the cotangent bundle T^*S^1 cut open along q = pi, with the energy
H(q, p) = p^2/2 - cos q. The Hamiltonian field X_H = p d/dq - sin q d/dp is tangent to the level curves of H: closed
orbits (swings) at H = -0.5, 0, 0.5, the separatrix p = +-2 cos(q/2) at H = 1, and orbits that go round (H = 1.6
and 2.6), above and below. The arrows follow the curves in the direction of the flow. (b) The same curves on the
cylinder S^1 x R, where q is the angle around the axis and p the height. The swings and the separatrix sit on the
front, near the bottom position q = 0. The parts of the curves on the back of the cylinder are thin and dotted.

The program checks that H is constant on the parametrization q = 2 arcsin(k sin s), p = 2k cos s of the swings
(H = 2k^2 - 1) and on the separatrix and the rotations, that the field X_H satisfies i_{X_H} omega = dH for
omega = dq ^ dp, that a Runge-Kutta solution of the flow keeps H to 1e-9, and that the flow keeps the area of a small
triangle of initial points (the flow keeps omega).
"""

import math

import numpy as np

from g4kit import Scene, grid
from mhb.figlib import FULL, figure


def H(q, p):
    return p * p / 2 - math.cos(q)


def XH(z):
    q, p = z
    return np.array([p, -math.sin(q)])


# i_X omega = omega(X, .) = X^q dp - X^p dq must equal dH = sin q dq + p dp.
for q, p in [(0.3, 1.1), (-2.0, 0.4), (2.9, -1.7)]:
    X = XH((q, p))
    assert abs(-X[1] - math.sin(q)) < 1e-15 and abs(X[0] - p) < 1e-15

ENERGIES_SWING = (-0.5, 0.0, 0.5)
KS = [math.sqrt((E + 1) / 2) for E in ENERGIES_SWING]
for E, k in zip(ENERGIES_SWING, KS):
    for s in np.linspace(0, 2 * math.pi, 37):
        q, p = 2 * math.asin(k * math.sin(s)), 2 * k * math.cos(s)
        assert abs(H(q, p) - E) < 1e-12
for q in np.linspace(-math.pi, math.pi, 41):
    assert abs(H(q, 2 * math.cos(q / 2)) - 1) < 1e-12
ENERGIES_ROT = (1.6, 2.6)
for E in ENERGIES_ROT:
    for q in np.linspace(-math.pi, math.pi, 41):
        assert abs(H(q, math.sqrt(2 * (E + math.cos(q)))) - E) < 1e-12


def rk4(z, h, n):
    z = np.array(z, float)
    for _ in range(n):
        k1 = XH(z); k2 = XH(z + h / 2 * k1); k3 = XH(z + h / 2 * k2); k4 = XH(z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return z


z0 = np.array([0.5, 0.8])
z1 = rk4(z0, 1e-3, 3000)
assert abs(H(*z1) - H(*z0)) < 1e-9
tri = [z0, z0 + [1e-3, 0], z0 + [0, 1e-3]]
img = [rk4(z, 1e-3, 3000) for z in tri]


def tarea(a, b, c):
    return ((b - a)[0] * (c - a)[1] - (b - a)[1] * (c - a)[0]) / 2


assert abs(tarea(*img) / tarea(*tri) - 1) < 1e-4


def curves():
    """The level curves as lists of (q, p), each with the direction of the flow."""
    out = []
    for k in KS:
        out.append(("swing", [(2 * math.asin(k * math.sin(s)), 2 * k * math.cos(s))
                              for s in np.linspace(0, 2 * math.pi, 181)]))
    qs = np.linspace(-math.pi, math.pi, 181)
    out.append(("sep", [(q, 2 * math.cos(q / 2)) for q in qs]))
    out.append(("sep", [(q, -2 * math.cos(q / 2)) for q in qs[::-1]]))
    for E in ENERGIES_ROT:
        out.append(("rot", [(q, math.sqrt(2 * (E + math.cos(q)))) for q in qs]))
        out.append(("rot", [(q, -math.sqrt(2 * (E + math.cos(q)))) for q in qs[::-1]]))
    return out


CURVES = curves()
COLOR = {"swing": "series1", "sep": "ink", "rot": "series2"}
PS = 0.48


def cyl(q, p):
    return np.array([math.sin(q), -math.cos(q), PS * p])


CYL = grid(lambda u, v: np.array([math.sin(u), -math.cos(u), v]), -math.pi, math.pi, -1.7, 1.7, 36, 8)
ALT = ("Two panels. On the left, the phase plane of a pendulum: nested closed curves around the origin, an eye "
       "shaped curve through the points at the left and the right edge, and wavy curves above and below it, each "
       "with arrows that point along it, to the right on top and to the left below. On the right, the same curves "
       "drawn on a vertical cylinder.")


@figure("g4-dfm-pendulum", size=(FULL, 2.3), panels=2, ratios=(1.35, 1), view=(-90, 28), share=False, alt=ALT)
def pendulum(a, b):
    a.axes(-math.pi - 0.15, math.pi + 0.6, -3.4, 3.4, xlabel="q", ylabel="p", xticks=(-math.pi, math.pi), yticks=(),
           xticklabels=(r"-\pi", r"\pi"), yticklabels=(), halo=True)
    for kind, pts in CURVES:
        col = COLOR[kind]
        a.path(pts, color=col, width=0.8)
        m = 3 * len(pts) // 4 if kind != "swing" else 0
        if kind == "sep" or kind == "rot":
            m = 3 * len(pts) // 4 - 4
        seg = pts[m:m + 8] if kind != "swing" else pts[14:22]
        a.path(seg, color=col, width=0.8, arrow="->")
    a.point((0, 0), r=1.4)
    a.point((-math.pi, 0), r=1.4, hollow=True)
    a.point((math.pi, 0), r=1.4, hollow=True)
    s = Scene(b)
    s.surface(CYL, color="muted", edge="muted", width=0.05, k=(0.78, 0.93))
    s.draw()
    eye = s.cam.eye / np.linalg.norm(s.cam.eye)

    def front(qp):
        return math.sin(qp[0]) * eye[0] - math.cos(qp[0]) * eye[1] > 0

    for kind, pts in CURVES:
        # Split each curve into runs on the front and on the back of the cylinder; neighbouring runs share a point,
        # so the curve stays connected. The back runs are thin and dotted, the front runs solid.
        runs, cur = [], [pts[0]]
        for qp in pts[1:]:
            if front(qp) != front(cur[-1]):
                runs.append(cur)
                cur = [cur[-1]]
            cur.append(qp)
        runs.append(cur)
        for run in runs:
            vis = front(run[len(run) // 2]) if len(run) > 2 else front(run[-1])
            xyz = [cyl(*qp) * np.array([1.01, 1.01, 1.0]) for qp in run]
            if vis:
                b.path(xyz, color=COLOR[kind], width=0.7)
            else:
                b.path(xyz, color=COLOR[kind], width=0.4, dash="hidden")
        if kind == "swing":
            seg = pts[0:7]   # the top of the swing, at q = 0 on the front, moving to the right
            assert all(front(qp) for qp in seg)
            b.path([cyl(*qp) * np.array([1.01, 1.01, 1.0]) for qp in seg], color=COLOR[kind], width=0.7, arrow="->")
