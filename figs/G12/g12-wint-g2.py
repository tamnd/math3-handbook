"""G12, Chapter 9, fig:wint-g2.

The dominant weights a omega_1 + b omega_2 of G2 with a + 2b <= 4, with the dimensions of the representations.

The program makes the 12 roots from the base by reflections, computes the dimensions by the product over the positive roots,
and checks 1, 7, 14, 27, 64, 77, 77 and that no other weight has a dimension of at most 77.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

B1 = np.array([1.0, 0.0])
B2 = math.sqrt(3) * np.array([math.cos(math.radians(150)), math.sin(math.radians(150))])
W1, W2 = 2 * B1 + B2, 3 * B1 + 2 * B2
assert np.allclose([2 * (B2 @ B1) / (B1 @ B1), 2 * (B1 @ B2) / (B2 @ B2)], [-3, -1])
pairs = {(1, 0), (0, 1)}                # the roots m alpha_1 + n alpha_2 as pairs (m, n)
while True:
    more = {q for m, n in pairs for q in ((3 * n - m, n), (m, m - n))}      # the two reflections
    if more <= pairs:
        break
    pairs |= more
roots = [m * B1 + n * B2 for m, n in pairs]
assert len(roots) == 12
assert np.allclose([2 * (w @ b) / (b @ b) for w in (W1, W2) for b in (B1, B2)], [1, 0, 0, 1])
RHO = W1 + W2
POS = [v for v in roots if v @ RHO > 0]
assert len(POS) == 6 and np.allclose(sum(POS) / 2, RHO)


def dim(a, b):
    v = a * W1 + b * W2 + RHO
    d = math.prod((v @ r) / (RHO @ r) for r in POS)
    assert abs(d - round(d)) < 1e-6
    return round(d)


DIM = {(a, b): dim(a, b) for a in range(5) for b in range(3) if a + 2 * b <= 4}
assert sorted(dim(a, b) for a in range(12) for b in range(12))[:7] == [1, 7, 14, 27, 64, 77, 77]
assert sorted(DIM.values()) == [1, 7, 14, 27, 64, 77, 77, 182, 189]
assert math.isclose(math.degrees(math.acos(W1 @ W2 / np.linalg.norm(W1) / np.linalg.norm(W2))), 30)
TOP = 2.3 * math.sqrt(3)
ALT = ("A narrow shaded cone with an angle of 30 degrees that opens upward, with nine marked points and numbers from 1 to 189. "
       "Small dots of a triangular lattice lie around it, and two arrows start at the corner of the cone.")


@figure("g12-wint-g2", size=(3.9, 3.5), alt=ALT)
def picture(c):
    c.path([(0, 0), (TOP / math.sqrt(3), TOP), (0, TOP)], closed=True, color=None, fill=tint("accent", 0.8), layer=0)
    for a in range(-9, 10):
        for b in range(-6, 7):
            p = a * W1 + b * W2
            if -2.1 < p[0] < 3.3 and -0.9 < p[1] < TOP and (a, b) not in DIM and (a, b) != (0, 0):
                c.point(p, color="muted", r=0.9)
    for v, name, pos in ((B1, r"\alpha_1", "below"), (B2, r"\alpha_2", "above")):
        c.path([(0, 0), v], color="accent", width=1.2, arrow="->")
        c.label(v, name, pos=pos, gap=5)
    for (a, b), d in DIM.items():
        c.point(a * W1 + b * W2, color="ink", r=2.2)
        c.label(a * W1 + b * W2, str(d), pos="below" if d == 1 else "right", gap=5)
