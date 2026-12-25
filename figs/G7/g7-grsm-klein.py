"""G7, Chapter 10, fig:grsm-klein. Points of a quadric surface and the lines of space for which they stand.

The program checks on the left that the segment p q lies in the surface and the segment p r does not. On the right it
computes the Pluecker coordinates and checks that the lines p and q meet, that the lines between them are combinations
of the coordinates of p and q, and that the line r meets neither.
"""

from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure, style, tint

H, SHARES = 1.3, (0.25, 0.5, 0.75)
rule = lambda a, s, z: np.array([np.cos(a) - s * z * np.sin(a), np.sin(a) + s * z * np.cos(a), z])
form = lambda x: x[0] ** 2 + x[1] ** 2 - x[2] ** 2 - 1
A0, A1 = np.radians(-88), np.radians(-32)
P, Q, R = rule(A0, 1, -0.75), rule(A0, 1, 0.85), rule(A1, 1, 0.55)
assert all(abs(form(P + t * (Q - P))) < 1e-12 for t in np.linspace(-1, 2, 9))
assert abs(form(R)) < 1e-12 and abs(form((P + R) / 2)) > 1e-2 and abs(form((Q + R) / 2)) > 1e-2

PAIRS = list(combinations(range(4), 2))


def pluecker(p, q):
    a, b = np.append(1.0, p), np.append(1.0, q)
    return np.array([a[i] * b[j] - a[j] * b[i] for i, j in PAIRS])


def meet(p, q):
    return p[0] * q[5] - p[1] * q[4] + p[2] * q[3] + p[3] * q[2] - p[4] * q[1] + p[5] * q[0]


O = np.zeros(3)                                                # the common point of the lines p and q
DP, DQ = np.array([1.0, -0.55, 0.0]), np.array([1.0, 0.75, 0.0])
LP, LQ = pluecker(O, DP), pluecker(O, DQ)
FAN = [(1 - t) * DP + t * DQ for t in SHARES]
assert abs(meet(LP, LQ)) < 1e-12
for t, d in zip(SHARES, FAN):
    assert np.allclose(pluecker(O, d), (1 - t) * LP + t * LQ)
R0, R1 = np.array([-0.95, 1.2, -0.75]), np.array([-0.45, 0.95, 1.15])
assert min(abs(meet(pluecker(R0, R1), l)) for l in (LP, LQ)) > 0.1

ALT = ("Left, a surface with the shape of a cooling tower with three marked points. The points p and q are joined by a "
       "thick straight segment on the surface with three small dots between them, and the point r lies apart. Right, two "
       "thick lines p and q in space that meet in a point, with three thin lines between them in the same plane. A third "
       "thick line r passes behind and meets neither.")


@figure("g7-grsm-klein", size=(FULL * 0.9, 2.3), panels=2, view=(-62, 17), share=False, alt=ALT)
def klein(cs):
    left, right = cs
    eye = np.asarray(left.camera.eye, float)
    side = lambda p: (p * [1, 1, -1]) @ eye
    for a in np.linspace(0, 2 * np.pi, 28, endpoint=False):
        for s in (1, -1):
            p0, p1 = rule(a, s, -H), rule(a, s, H)
            f0, f1 = side(p0), side(p1)
            k = [0.0, 1.0] if f0 * f1 >= 0 else [0.0, f0 / (f0 - f1), 1.0]
            for u0, u1 in zip(k, k[1:]):
                if side(p0 + (u0 + u1) / 2 * (p1 - p0)) > 0:
                    left.segment3(p0 + u0 * (p1 - p0), p0 + u1 * (p1 - p0), color=tint("accent", 0.6), width=0.4)
    t = np.linspace(0, 2 * np.pi, 73)
    for z in (-H, H):
        ring = np.array([np.hypot(1, z) * np.cos(t), np.hypot(1, z) * np.sin(t), z + 0 * t]).T
        for a, b in zip(ring, ring[1:]):
            if z > 0 or side((a + b) / 2) > 0:
                left.segment3(a, b, color="muted", width=style.CTRL)
    near = 6 * eye
    left.segment3(P + near, Q + near, color="accent", width=1.7)
    for u in SHARES:
        left.point(P + u * (Q - P) + near, color="accent", r=1.3)
    for p, name, pos in ((P, "p", "left"), (Q, "q", "left"), (R, "r", "right")):
        left.point(p + near, color="ink", r=2.1)
        left.label(p + near, name, pos=pos, gap=5, halo=True)
    S = 1.0
    right.polygon3([(-S, -S, 0), (S, -S, 0), (S, S, 0), (-S, S, 0)], fill="accent", k=0.88, opacity=1.0, edge="muted")
    for d in FAN:
        right.segment3(-1.25 * d + near / 6, 1.25 * d + near / 6, color="accent", width=0.6)
    for d, name in ((DP, "p"), (DQ, "q")):
        right.segment3(-1.3 * d + near / 6, 1.3 * d + near / 6, color="ink", width=1.4)
        right.label(1.3 * d, name, pos="right")
    right.point(O + near, color="ink", r=2.1)
    right.segment3(R0, R1, color="ink", width=1.4)
    right.label(R1, "r", pos="above")
