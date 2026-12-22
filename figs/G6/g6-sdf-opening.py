"""G6, Chapter 3, fig:sdf-opening. The differential dz on a torus, as a field of tangent vectors.

The lattice has omega_1 = 1 and omega_2 = 0.3 + 0.9i. (a) At the points a omega_1 + b omega_2 of a grid in the
parallelogram the arrow is 0.17 times the vector v with dz(v) = 1, which is the number 1. (b) The torus
T(u, v) = ((R + r cos v) cos u, (R + r cos v) sin u, r sin v) with u = 2 pi a and v = 2 pi b. The vector 1 = omega_1 is
the derivative in a, so its image is 2 pi dT/du, tangent to the horizontal circles. The arrows show it at the visible
points of a finer grid, all multiplied by the same number. The program checks that the image vectors have the third
coordinate 0, are nowhere 0, are tangent to the torus, and have lengths between 2 pi (R - r) and 2 pi (R + r).
"""

import math

import numpy as np

from mhb.figlib import FULL, Camera, figure, tint

W1, W2 = complex(1, 0), complex(0.3, 0.9)

R, RT = 1.0, 0.42
AZ, EL = -58, 34
CAM = Camera(AZ, EL)


def T(u, v):
    return np.array([(R + RT * math.cos(v)) * math.cos(u), (R + RT * math.cos(v)) * math.sin(u), RT * math.sin(v)])


NU, NV = 64, 28
US = np.linspace(0, 2 * math.pi, NU + 1)
VS = np.linspace(0, 2 * math.pi, NV + 1)
FACES = [np.array([T(US[i], VS[j]), T(US[i + 1], VS[j]), T(US[i + 1], VS[j + 1]), T(US[i], VS[j + 1])])
         for i in range(NU) for j in range(NV)]
TRI = np.array([q[[0, 1, 2]] for q in FACES] + [q[[0, 2, 3]] for q in FACES])
T2, TD = CAM.project(TRI), CAM.depth(TRI)
LIGHT = np.array([-0.4, -0.5, 1.0]) / np.linalg.norm([-0.4, -0.5, 1.0])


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


def field(a, b):
    """The image of the vector 1 at the point a + b omega_2, the derivative of T(2 pi a, 2 pi b) in a."""
    u, v = 2 * math.pi * a, 2 * math.pi * b
    rho = 2 * math.pi * (R + RT * math.cos(v))
    return np.array([-rho * math.sin(u), rho * math.cos(u), 0.0])


def normal(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


for ga in np.linspace(0, 1, 9):
    for gb in np.linspace(0, 1, 9):
        w = field(ga, gb)
        num = (T(2 * math.pi * (ga + 1e-5), 2 * math.pi * gb) - T(2 * math.pi * (ga - 1e-5), 2 * math.pi * gb)) / 2e-5
        assert np.allclose(w, num, atol=1e-6)
        assert abs(w @ normal(2 * math.pi * ga, 2 * math.pi * gb)) < 1e-12
        assert 2 * math.pi * (R - RT) - 1e-9 <= np.linalg.norm(w) <= 2 * math.pi * (R + RT) + 1e-9

ALT = ("Two panels. (a) A slanted parallelogram with corners 0, omega 1, omega 1 plus omega 2 and omega 2. Sixteen "
       "short arrows of equal length inside it all point to the right. (b) A torus in space. Short arrows on its "
       "surface run round the ring in the horizontal direction; those on the outer side are longer than those near "
       "the hole.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-sdf-opening", size=(FULL * 0.9, 2.2), panels=2, ratios=(1.0, 1.15), share=False, view=(AZ, EL), alt=ALT)
def plot(p, q):
    corners = [0, W1, W1 + W2, W2]
    p.region([xy(complex(z)) for z in corners], color="accent", k=0.85)
    p.path([xy(complex(z)) for z in corners], color="ink", width=0.7, closed=True)
    for i in range(4):
        for j in range(4):
            z = (i + 0.5) / 4 * W1 + (j + 0.5) / 4 * W2
            p.arrow(xy(z - 0.085), xy(z + 0.085), color="ink", width=0.9)
    p.label((0, 0), "0", pos="below left", size="footnotesize")
    p.label(xy(W1), r"\omega_1", pos="below right", size="footnotesize")
    p.label(xy(W2), r"\omega_2", pos="above left", size="footnotesize")
    p.label(xy(W1 + W2), r"\omega_1 + \omega_2", pos="above right", size="footnotesize")

    for f in sorted(FACES, key=lambda f: float(CAM.depth(f.mean(axis=0)))):
        n = np.cross(f[2] - f[0], f[3] - f[1])
        n = n / np.linalg.norm(n)
        if float(n @ CAM.eye) < -0.05:
            continue
        col = tint("accent", 0.55 + 0.4 * max(0.0, float(n @ LIGHT)))
        q.path(f, color=col, width=0.25, closed=True, fill=col, layer=1)
    for j in range(8):
        for i in range(16):
            a, b = (i + 0.5 * (j % 2)) / 16, (j + 0.5) / 8
            s = T(2 * math.pi * a, 2 * math.pi * b)
            e = s + 0.034 * field(a, b)
            if hidden(s) or hidden(e, 0.05) or float(normal(2 * math.pi * a, 2 * math.pi * b) @ CAM.eye) < 0.2:
                continue
            q.arrow(s, e, color="ink", width=0.8)
