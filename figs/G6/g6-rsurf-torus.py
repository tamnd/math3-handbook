"""G6, Chapter 1, fig:rsurf-torus. A lattice in C, its fundamental parallelogram, a chart disc, and the torus.

(a) The points m + n omega_2 with real part in [-1.4, 2.4] of the lattice of omega_1 = 1 and omega_2 = 0.3 + 0.9i,
the shaded parallelogram with corners 0, 1, 1 + omega_2 and omega_2, whose bottom and top sides carry one mark and
whose left and right sides carry two (placed off the disc), and the disc D(a, eps) about a = 0.62 + 0.42i with eps
half the length of the shortest nonzero lattice vector.
(b) The torus ((R + r cos v) cos u, (R + r cos v) sin u, r sin v) with R = 1 and r = 0.42, cut into small
quadrilaterals drawn from back to front. The sides marked once become the circle v = pi/2 and the sides marked twice
the circle u = U0 = -15 degrees; they meet at the one point that the four corners become. A part of a circle behind
the surface is dashed. The program finds the shortest nonzero lattice vector by a search over |m|, |n| <= 6, checks
that it is omega_2 with length sqrt(0.9), that eps is half of it, so the disc meets no translate of itself, and that
the two circles of the torus meet in one point.
"""

import math

import numpy as np

from mhb.figlib import FULL, Camera, figure, tint

W1, W2 = complex(1, 0), complex(0.3, 0.9)
VECS = [m * W1 + n * W2 for m in range(-6, 7) for n in range(-6, 7) if (m, n) != (0, 0)]
SHORT = min(abs(v) for v in VECS)
assert abs(SHORT - math.sqrt(0.3 ** 2 + 0.9 ** 2)) < 1e-12 and abs(SHORT - math.sqrt(0.9)) < 1e-12
assert [v for v in VECS if abs(abs(v) - SHORT) < 1e-12] in ([W2, -W2], [-W2, W2])
EPS = SHORT / 2
assert abs(EPS - 0.5 * math.sqrt(0.9)) < 1e-12
A = complex(0.62, 0.42)
# two discs of radius eps about points that differ by a lattice vector do not meet
assert all(abs(v) >= 2 * EPS - 1e-12 for v in VECS)

R, RT = 1.0, 0.42
AZ, EL = -58, 32
CAM = Camera(AZ, EL)
U0 = math.radians(-15)
V0 = math.pi / 2


def T(u, v):
    return np.array([(R + RT * math.cos(v)) * math.cos(u), (R + RT * math.cos(v)) * math.sin(u), RT * math.sin(v)])


# the circles v = V0 and u = U0 meet only at (U0, V0)
G = np.linspace(0, 2 * math.pi, 360, endpoint=False)
LONG = np.array([T(u, V0) for u in G])
MER = np.array([T(U0, v) for v in G])
dist = np.linalg.norm(LONG[:, None, :] - MER[None, :, :], axis=2)
assert np.sum(dist < 1e-9) == 1 and np.allclose(LONG[np.argmin(dist.min(axis=1))], T(U0, V0))

NU, NV = 64, 28
US = np.linspace(0, 2 * math.pi, NU + 1)
VS = np.linspace(0, 2 * math.pi, NV + 1)
FACES = [np.array([T(US[i], VS[j]), T(US[i + 1], VS[j]), T(US[i + 1], VS[j + 1]), T(US[i], VS[j + 1])])
         for i in range(NU) for j in range(NV)]
TRI = np.array([q[[0, 1, 2]] for q in FACES] + [q[[0, 2, 3]] for q in FACES])
T2, TD = CAM.project(TRI), CAM.depth(TRI)
LIGHT = np.array([-0.4, -0.5, 1.0]) / np.linalg.norm([-0.4, -0.5, 1.0])

ALT = ("Two panels. (a) Dots of a slanted lattice in three rows. The parallelogram with corners 0, omega 1, omega 1 "
       "plus omega 2 and omega 2 is shaded; its bottom and top sides carry one small mark and its left and right "
       "sides two. Arrows go from 0 to omega 1 and to omega 2. A dashed circle about a point a, with a radius marked "
       "epsilon, lies over the parallelogram. (b) A torus. A circle round the top of the ring carries one mark, and a "
       "circle round the tube carries two; the two circles meet at one dot.")


def hidden(p, eps=0.02):
    """True when a triangle of the torus is in front of the point p."""
    q, d = CAM.project(p), CAM.depth(p)
    a, b, c = T2[:, 0], T2[:, 1], T2[:, 2]
    v0, v1, v2 = b - a, c - a, q - a
    den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
    ok = np.abs(den) > 1e-12
    den = np.where(ok, den, 1.0)
    l1 = (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / den
    l2 = (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / den
    l0 = 1 - l1 - l2
    inside = ok & (l0 >= -1e-9) & (l1 >= -1e-9) & (l2 >= -1e-9)
    dz = l0 * TD[:, 0] + l1 * TD[:, 1] + l2 * TD[:, 2]
    return bool(np.any(inside & (dz > d + eps)))


def draw_curve(c, pts, color, width):
    flags = [hidden(p) for p in pts]
    run, state = [pts[0]], flags[0]

    def out(run, state):
        if len(run) > 1:
            c.path(run, color=color, width=width * (0.5 if state else 1), dash="dashed" if state else "solid")

    for p, f in zip(pts[1:], flags[1:]):
        run.append(p)
        if f != state:
            out(run, state)
            run, state = [p], f
    out(run, state)


def xy(z):
    return (z.real, z.imag)


@figure("g6-rsurf-torus", size=(FULL * 0.9, 2.15), panels=2, ratios=(1.25, 1.0), share=False, view=(AZ, EL), alt=ALT)
def plot(a, b):
    corners = [0, W1, W1 + W2, W2]
    a.region([xy(z) for z in corners], color="accent", k=0.8)
    for k in range(4):
        p, q = corners[k], corners[(k + 1) % 4]
        a.segment(xy(p), xy(q), color="ink", width=0.8)
        f = (0.2, 0.75, 0.2, 0.75)[k]
        a.equal_marks(xy(p + (f - 0.06) * (q - p)), xy(p + (f + 0.06) * (q - p)), n=1 if k % 2 == 0 else 2)
    for n in (-1, 0, 1):
        for m in range(-3, 4):
            z = m * W1 + n * W2
            if -1.4 <= z.real <= 2.4:
                a.point(xy(z), r=1.3, color="muted" if z not in corners else "ink")
    a.arrow((0, 0), xy(W1 * 0.97), color="ink", width=0.8)
    a.arrow((0, 0), xy(W2 * 0.96), color="ink", width=0.8)
    a.label((0, 0), "0", pos="below left", size="footnotesize")
    a.label(xy(W1), r"\omega_1", pos="below right", size="footnotesize")
    a.label(xy(W2), r"\omega_2", pos="above left", size="footnotesize")
    a.circle(xy(A), EPS, color="ink", width=0.7, dash="dashed")
    a.point(xy(A), r=1.4)
    a.label(xy(A), "a", pos="below left", size="footnotesize")
    e = A + EPS * complex(math.cos(0.5), math.sin(0.5))
    a.segment(xy(A), xy(e), color="ink", width=0.5)
    a.label(xy((A + e) / 2), r"\varepsilon", pos="above left", size="footnotesize")

    order = sorted(FACES, key=lambda q: float(CAM.depth(q.mean(axis=0))))
    for q in order:
        n = np.cross(q[2] - q[0], q[3] - q[1])
        n = n / np.linalg.norm(n)
        if float(n @ CAM.eye) < -0.05:
            continue
        col = tint("accent", 0.45 + 0.45 * max(0.0, float(n @ LIGHT)))
        b.path(q, color=col, width=0.25, closed=True, fill=col, layer=1)
    gg = np.linspace(0, 2 * math.pi, 361)
    draw_curve(b, [T(u, V0) for u in gg], "ink", 1.2)
    draw_curve(b, [T(U0, v) for v in gg], "ink", 1.2)
    b.point(T(U0, V0), r=1.8)
    u1 = U0 + 0.9
    b.equal_marks(T(u1 - 0.12, V0), T(u1 + 0.12, V0), n=1)
    v1 = V0 - 1.35
    b.equal_marks(T(U0, v1 - 0.2), T(U0, v1 + 0.2), n=2)
