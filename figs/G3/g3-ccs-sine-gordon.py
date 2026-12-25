"""G3, Chapter 12, fig:ccs-sine-gordon.

Left: the kink theta = 4 arctan e^(u + v) of ex:ccs-kink along the line v = 0, for -5 <= u <= 5. Middle: the surface
that alg:ccs-goursat and alg:ccs-surface build from the values of the kink on two sides of the square
[-2.2, -0.2]^2, with n = 100 steps, and its asymptotic net. Right: Kuen's surface
x = 2 (cos u + u sin u) sin v / D, y = 2 (sin u - u cos u) sin v / D, z = log tan(v/2) + 2 cos v / D with
D = 1 + u^2 sin^2 v, for |u| <= 4.5 and 0.1 <= v <= pi - 0.1.

The method: the program runs the two algorithms of examples/G3/sinegordon in Python. It checks that the grid of theta
is within 2e-4 of the kink, that the computed surface has |K + 1| < 2e-3 and E, G within 1e-3 of 1 by central
differences at inner points, that the lines u + v = const are circles about one axis, which the picture turns to
the vertical, and that Kuen's surface has K = -1 at sample points.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

U0, H, N = -2.2, 0.02, 100


def kink(u, v):
    return 4 * math.atan(math.exp(u + v))


def goursat(a, b, h):
    n = len(a) - 1
    th = np.zeros((n + 1, n + 1))
    th[:, 0], th[0, :] = a, b
    for i in range(n):
        for j in range(n):
            base = th[i + 1, j] + th[i, j + 1] - th[i, j]
            t = base
            for _ in range(3):
                m = (th[i, j] + th[i + 1, j] + th[i, j + 1] + t) / 4
                t = base + h * h * math.sin(m)
            th[i + 1, j + 1] = t
    return th


def along_u(f, t, tu):
    x, xu, xv, nn = f
    c, s = math.cos(t) / math.sin(t), 1 / math.sin(t)
    return np.array([xu, c * tu * xu - s * tu * xv, math.sin(t) * nn, c * xu - s * xv])


def along_v(f, t, tv):
    x, xu, xv, nn = f
    c, s = math.cos(t) / math.sin(t), 1 / math.sin(t)
    return np.array([xv, math.sin(t) * nn, c * tv * xv - s * tv * xu, c * xv - s * xu])


def surface(th, h):
    n = len(th) - 1
    t0 = th[0, 0]
    f = np.array([[0, 0, 0], [1, 0, 0], [math.cos(t0), math.sin(t0), 0], [0, 0, 1]], float)
    row = [f]
    for i in range(n):
        tm, tu = (th[i, 0] + th[i + 1, 0]) / 2, (th[i + 1, 0] - th[i, 0]) / h
        half = row[i] + h / 2 * along_u(row[i], th[i, 0], tu)
        row.append(row[i] + h * along_u(half, tm, tu))
    x = np.zeros((n + 1, n + 1, 3))
    for i in range(n + 1):
        f = row[i]
        x[i, 0] = f[0]
        for j in range(n):
            tm, tv = (th[i, j] + th[i, j + 1]) / 2, (th[i, j + 1] - th[i, j]) / h
            half = f + h / 2 * along_v(f, th[i, j], tv)
            f = f + h * along_v(half, tm, tv)
            x[i, j + 1] = f[0]
    return x


def curvature(x, i, j, h):
    xu, xv = (x[i + 1, j] - x[i - 1, j]) / (2 * h), (x[i, j + 1] - x[i, j - 1]) / (2 * h)
    xuu = (x[i + 1, j] - 2 * x[i, j] + x[i - 1, j]) / h ** 2
    xvv = (x[i, j + 1] - 2 * x[i, j] + x[i, j - 1]) / h ** 2
    xuv = (x[i + 1, j + 1] - x[i + 1, j - 1] - x[i - 1, j + 1] + x[i - 1, j - 1]) / (4 * h * h)
    nn = np.cross(xu, xv)
    nn /= np.linalg.norm(nn)
    E, F, G = xu @ xu, xu @ xv, xv @ xv
    return ((nn @ xuu) * (nn @ xvv) - (nn @ xuv) ** 2) / (E * G - F * F), E, G


GRID = [U0 + k * H for k in range(N + 1)]
TH = goursat([kink(u, U0) for u in GRID], [kink(U0, v) for v in GRID], H)
assert max(abs(TH[i, j] - kink(GRID[i], GRID[j])) for i in range(N + 1) for j in range(N + 1)) < 2e-4
X = surface(TH, H)
for i in range(5, N, 15):
    for j in range(5, N, 15):
        k, E, G = curvature(X, i, j, H)
        assert abs(k + 1) < 2e-3 and abs(E - 1) < 1e-3 and abs(G - 1) < 1e-3


def circle3(p1, p2, p3):
    """The centre and the unit normal of the circle through three points in space."""
    a, b = p2 - p1, p3 - p1
    n = np.cross(a, b)
    c = p1 + (np.cross(n, a) * (b @ b) + np.cross(b, n) * (a @ a)) / (2 * (n @ n))
    return c, n / np.linalg.norm(n)


def line_w(k):
    """The points X[i, k - i] on the line u + v = const through the grid."""
    return [X[i, k - i] for i in range(max(0, k - N), min(N, k) + 1)]


C1, A1 = circle3(*[line_w(60)[t] for t in (0, 30, 60)])
C2, A2 = circle3(*[line_w(140)[t] for t in (0, 30, 60)])
AXIS = (C1 - C2) / np.linalg.norm(C1 - C2)        # up the horn, toward smaller u + v
assert abs(abs(A1 @ AXIS) - 1) < 1e-3 and abs(abs(A2 @ AXIS) - 1) < 1e-3
for k in (40, 100, 160):
    pts = np.array(line_w(k))
    d = pts - C1
    rad = np.linalg.norm(d - np.outer(d @ AXIS, AXIS), axis=1)
    assert rad.max() - rad.min() < 1e-3
E1 = np.cross(AXIS, [1.0, 0.0, 0.0])
E1 /= np.linalg.norm(E1)
E2 = np.cross(AXIS, E1)
XR = np.einsum("ijk,lk->ijl", X - C1, np.array([E1, E2, AXIS]))
MID = XR[N // 2, N // 2]
AZ = math.degrees(math.atan2(MID[1], MID[0]))


def kuen(u, v):
    d = 1 + u * u * math.sin(v) ** 2
    return np.array([2 * (math.cos(u) + u * math.sin(u)) * math.sin(v) / d,
                     2 * (math.sin(u) - u * math.cos(u)) * math.sin(v) / d,
                     math.log(math.tan(v / 2)) + 2 * math.cos(v) / d])


def gauss(x, u, v, h=1e-4):
    P = np.array([[x(u + a * h, v + b * h) for b in (-1, 0, 1)] for a in (-1, 0, 1)])
    return curvature(P, 1, 1, h)[0]


for u in (-3.0, -1.2, 0.4, 2.5):
    for v in (0.5, 1.2, 2.0, 2.7):
        assert abs(gauss(kuen, u, v) + 1) < 1e-4
ALT = ("Three panels. Left: a graph of an S-shaped curve against u that rises from 0 to 2 pi and passes pi at u = 0. "
       "Middle: a curved patch of surface shaped like part of a horn, ruled by two families of curves that cross in "
       "rhombi. Right: Kuen's surface, of which a part is drawn: a wide tube with an open top at the upper left, a "
       "narrower middle and an open bottom, and at the right a small round disc that is joined to the middle.")


@figure("g3-ccs-sine-gordon", size=(FULL, 2.2), panels=3, share=False, ratios=(1.1, 1, 1), view=(-50, 20), alt=ALT)
def sine_gordon(a, b, c):
    a.aspect = "auto"
    a.axes(-5, 5, 0, 7.4, xlabel="u", ylabel=r"\theta", xticks=[-4, -2, 2, 4],
           yticks=[math.pi, 2 * math.pi], yticklabels=[r"\pi", r"2\pi"], origin=(0, 0), halo=True)
    a.path([(u, kink(u, 0)) for u in np.linspace(-5, 5, 201)], color="accent", width=1.1)
    a.path([(-5, math.pi), (5, math.pi)], color="muted", width=0.4, dash="dashed")
    b.camera = Camera(AZ, 15)
    s = Scene(b)
    step = 5
    S = XR[::step, ::step]
    s.surface(S, color="accent", edge="accent", width=0.05, k=(0.35, 0.85))
    for k in range(0, N + 1, 2 * step):
        s.curve(XR[k, ::step], color="ink", width=0.4, bias=0.01)
        s.curve(XR[::step, k], color="ink", width=0.4, bias=0.01)
    s.draw()
    s = Scene(c)
    s.surface(grid(kuen, -4.5, 4.5, 0.1, math.pi - 0.1, 60, 32), color="accent", edge="accent", width=0.03,
              k=(0.3, 0.9))
    s.draw()
