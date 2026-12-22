"""T2, Chapter 2, fig:nrmd-opening. The boxes of 1, t, t^2 and of 1, t, b in Q(t), t = cbrt(10), b = (1 + t + t^2)/3.

An element stands at (real embedding, real part and imaginary part of a complex embedding). The program checks that b is
a root of x^3 - x^2 - 3x - 3, that the volumes are 15 sqrt 3 and 5 sqrt 3, and that 4 V^2 is 2700 and 300.
"""

import math

import numpy as np

from mhb.figlib import figure

R, Z = 10 ** (1 / 3), complex(-0.5, math.sqrt(3) / 2)


def at(c):
    u, v = (sum(ci * s ** i for i, ci in enumerate(c)) for s in (R, R * Z))
    return np.array([u, v.real, v.imag])


ONE, T, T2, B = at((1, 0, 0)), at((0, 1, 0)), at((0, 0, 1)), at((1 / 3, 1 / 3, 1 / 3))
assert np.allclose(3 * B, ONE + T + T2)
for s in (R, R * Z, R / Z):
    b = (1 + s + s * s) / 3
    assert abs(b ** 3 - b ** 2 - 3 * b - 3) < 1e-9
V = abs(np.linalg.det([ONE, T, T2]))
W = abs(np.linalg.det([ONE, T, B]))
assert math.isclose(V, 15 * math.sqrt(3)) and math.isclose(W, 5 * math.sqrt(3))
assert math.isclose(4 * V * V, 2700) and math.isclose(4 * W * W, 300)

# a frame with the base (1, t) flat: e1 along t, e3 the normal of the base on the side of t^2
E1 = T / np.linalg.norm(T)
E3 = np.cross(ONE, T) / np.linalg.norm(np.cross(ONE, T))
E3 = E3 if E3 @ T2 > 0 else -E3
E2 = np.cross(E3, E1)
M = np.array([E1, E2, E3])
ONE, T, T2, B = (M @ p for p in (ONE, T, T2, B))
assert abs(ONE[2]) < 1e-9 and abs(T[2]) < 1e-9 and math.isclose(T2[2], 3 * B[2])   # one third of the height

ALT = ("A slanted box with edges 1, theta and theta squared. On the same base stands a shaded box with the edge b, "
       "whose top is at one third of the height of the large box.")


def faces(e):
    o = np.zeros(3)
    return [[o, ONE, ONE + T, T], [o, ONE, ONE + e, e], [o, T, T + e, e],
            [e, e + ONE, e + ONE + T, e + T], [T, T + ONE, T + ONE + e, T + e], [ONE, ONE + T, ONE + T + e, ONE + e]]


def edges(e):
    o = np.zeros(3)
    for a, b, c in ((ONE, T, e), (T, e, ONE), (ONE, e, T)):
        for s in (o, a, b, a + b):
            yield s, s + c


@figure("t2-nrmd-opening", size=(3.0, 3.1), view=(124, 18), alt=ALT)
def plot(c):
    for f in faces(B):
        c.polygon3(f, fill="accent", opacity=0.5)
    for p, q in edges(T2):
        c.segment3(p, q, color="muted", width=0.6)
    for p, q in edges(B):
        c.segment3(p, q, color="accent", width=0.8)
    o = np.zeros(3)
    for p, lab, pos in ((ONE, "1", "below"), (T, r"\theta", "below"), (T2, r"\theta^2", "below left"),
                        (B, "b", "below left")):
        c.arrow3(o, p, color="ink" if lab != "b" else "accent", width=1.0)
        c.point(p, r=1.4, color="ink" if lab != "b" else "accent")
        c.label(p, lab, pos=pos, size="footnotesize")
    c.point(o, r=1.4)
    c.label(o, "0", pos="below", size="footnotesize")
