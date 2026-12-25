"""G6, Chapter 3, fig:sdf-cycles. Two homologous loops on a torus, on which dz has equal periods.

The lattice has omega_1 = 1 and omega_2 = 0.3 + 0.9i. The loop gamma is s -> s omega_1 + 0.25 omega_2, and gamma' is
s -> s omega_1 + (0.58 + 0.07 sin 2 pi s) omega_2, for 0 <= s <= 1. (a) Both in the parallelogram, with the region
between them shaded. (b) Their images on the torus under a omega_1 + b omega_2 -> T(2 pi a, 2 pi b - 80 degrees), with
the same region in the darker tint. A part of a loop behind the torus is dashed. The program integrates dz along both
paths by the sum of the steps and checks that the results are omega_1, and that the loops do not meet.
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


B0 = 0.25
SHIFT = math.radians(-80)


def low(s):
    return B0


def high(s):
    return 0.58 + 0.07 * math.sin(2 * math.pi * s)


SS = np.linspace(0, 1, 361)
for f in (low, high):
    path = [s * W1 + f(s) * W2 for s in SS]
    total = sum(path[k + 1] - path[k] for k in range(len(path) - 1))
    assert abs(total - W1) < 1e-12
assert min(high(s) - low(s) for s in SS) > 0.2

ALT = ("Two panels. (a) A slanted parallelogram. A straight arrow line gamma crosses it from its left to its right "
       "side, and above it a wavy line gamma prime does the same; the band between them is shaded. (b) A torus. The "
       "two lines are closed loops round the ring, gamma on the outer side and gamma prime near the hole, and the "
       "band between them is shaded.")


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
    z = complex(z)
    return (z.real, z.imag)


def on(s, b):
    return T(2 * math.pi * s, 2 * math.pi * b + SHIFT)


@figure("g6-sdf-cycles", size=(FULL * 0.9, 2.2), panels=2, ratios=(1.0, 1.15), share=False, view=(AZ, EL), alt=ALT)
def plot(p, q):
    lo = [xy(s * W1 + low(s) * W2) for s in SS]
    hi = [xy(s * W1 + high(s) * W2) for s in SS]
    corners = [xy(z) for z in (0, W1, W1 + W2, W2)]
    p.region(corners, color="accent", k=0.92)
    p.region(lo + hi[::-1], color="accent", k=0.6)
    p.path(corners, color="ink", width=0.7, closed=True)
    p.path(lo, color="ink", width=1.2)
    p.path(hi, color="ink", width=1.2)
    p.arrow(lo[190], lo[205], width=1.2)
    p.arrow(hi[190], hi[205], width=1.2)
    p.label(lo[180], r"\gamma", pos="below", size="small")
    p.label(hi[100], r"\gamma'", pos="above", size="small")
    p.label((0, 0), "0", pos="below left", size="footnotesize")
    p.label(xy(W1), r"\omega_1", pos="below right", size="footnotesize")
    p.label(xy(W2), r"\omega_2", pos="above left", size="footnotesize")

    faces = []                                      # the mesh follows both loops: 14 strips in the band, 18 outside it
    for i in range(NU):
        s0, s1 = i / NU, (i + 1) / NU

        def level(s, k):
            lo_b, hi_b = low(s), high(s)
            return lo_b + (hi_b - lo_b) * k / 14 if k <= 14 else hi_b + (lo_b + 1 - hi_b) * (k - 14) / 18

        for k in range(32):
            faces.append((np.array([on(s0, level(s0, k)), on(s1, level(s1, k)), on(s1, level(s1, k + 1)),
                                    on(s0, level(s0, k + 1))]), k < 14))
    for f, band in sorted(faces, key=lambda g: float(CAM.depth(g[0].mean(axis=0)))):
        n = np.cross(f[2] - f[0], f[3] - f[1])
        n = n / np.linalg.norm(n)
        if float(n @ CAM.eye) < -0.05:
            continue
        k = max(0.0, float(n @ LIGHT))
        col = tint("accent", 0.35 + 0.35 * k) if band else tint("accent", 0.7 + 0.25 * k)
        q.path(f, color=col, width=0.25, closed=True, fill=col, layer=1)
    for f, name, s, pos in ((low, r"\gamma", 0.92, "below"), (high, r"\gamma'", 0.86, "above")):
        draw_curve(q, [on(s, f(s)) for s in SS], "ink", 1.2)
        q.arrow(on(s + 0.05, f(s + 0.05)), on(s + 0.065, f(s + 0.065)), width=1.2)
        q.label(on(s, f(s)), name, pos=pos, size="small")
