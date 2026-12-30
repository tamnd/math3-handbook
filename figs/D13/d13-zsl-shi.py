"""D13, Chapter 13, fig:zsl-shi. The Shi arrangement S_3 (x_i - x_j = 0, 1 for i < j) in the plane
U = {x_1 + x_2 + x_3 = 0} of R^3, in an orthonormal basis of U; the braid lines x_i = x_j are thick. Each region R
carries lambda(R) + (1, 1, 1), where lambda is the labelling of Pak and Stanley in the form of Stanley's notes
(Theorem 6.23): lambda_j counts the walls x_i = x_j with i < j and x_i < x_j on R, and lambda_i counts the walls
x_i = x_j + 1 with i < j and x_i > x_j + 1 on R. The four relatively bounded regions are shaded. Checked below: the
grid finds 16 regions; the 16 labels are distinct and are exactly the parking functions of length 3; the shaded
regions are the four regions that stay inside a disc of radius 1.6; and each label box keeps clear of every line, of
the rim, and of the other labels."""

import math
from itertools import combinations, product

import numpy as np

from mhb.figlib import figure
from mhb.figlib.tikz import text_size

F = np.array([[1, -1, 0], [1, 1, -2]], dtype=float)
F[0] /= np.linalg.norm(F[0])
F[1] /= np.linalg.norm(F[1])
R = 2.2
W_IN = 3.3
SCALE = (W_IN - 0.12) * 2.54 / (2 * R)
SIZE = "footnotesize"

LINES = []                                   # (unit normal, offset, braid?) for n . y = c in U
for i, j in combinations(range(3), 2):
    n = F @ (np.eye(3)[i] - np.eye(3)[j])
    for c in (0, 1):
        LINES.append((n / np.linalg.norm(n), c / np.linalg.norm(n), c == 0))


def label_of(y):
    x = F.T @ y
    lam = [0, 0, 0]
    for i, j in combinations(range(3), 2):
        if x[i] < x[j]:
            lam[j] += 1
        if x[i] - x[j] > 1:
            lam[i] += 1
    return "".join(str(a + 1) for a in lam)


g = np.arange(-R, R, 0.005) + 0.0013
X, Y = np.meshgrid(g, g + 0.0007)
m = X * X + Y * Y < R * R
X, Y = X[m], Y[m]
code = np.zeros(X.shape, dtype=np.int64)
dist = R - np.hypot(X, Y)
for k, (n, c, _) in enumerate(LINES):
    v = n[0] * X + n[1] * Y - c
    code |= (v > 0).astype(np.int64) << k
    dist = np.minimum(dist, np.abs(v))
REG = []
for cd in np.unique(code):
    sel = code == cd
    i = np.argmax(np.where(sel, dist, -1.0))
    y = np.array([X[i], Y[i]])
    far = float(np.max(np.hypot(X[sel], Y[sel])))
    REG.append((y, label_of(y), far < 1.6))
assert len(REG) == 16

PF = {"".join(map(str, w)) for w in product(range(1, 4), repeat=3)
      if all(b <= k + 1 for k, b in enumerate(sorted(w)))}
assert len(PF) == 16 and {lab for _, lab, _ in REG} == PF
assert sum(b for _, _, b in REG) == 4

w, h = text_size("111", SIZE)
w, h = w / SCALE, h / SCALE
for y, lab, _ in REG:
    for n, c, _ in LINES:
        assert abs(n @ y - c) > 0.5 * (w * abs(n[0]) + h * abs(n[1])) + 0.03, lab
    assert R - np.linalg.norm(y) > 0.5 * math.hypot(w, h) + 0.03, lab
for (p, a, _), (q, b, _) in combinations(REG, 2):
    assert abs(p[0] - q[0]) > w + 0.03 or abs(p[1] - q[1]) > h + 0.03, (a, b)


def clip(poly, n, c, keep):
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = keep * (n @ p - c), keep * (n @ q - c)
        if fp >= 0:
            out.append(p)
        if fp * fq < 0:
            out.append(p + fp / (fp - fq) * (q - p))
    return out


DISC = [R * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 240, endpoint=False)]
SHADE = []
for y, lab, bnd in REG:
    if bnd:
        poly = DISC
        for n, c, _ in LINES:
            poly = clip(poly, n, c, 1 if n @ y > c else -1)
        assert max(np.linalg.norm(p) for p in poly) < 1.6
        SHADE.append(poly)


def chord(n, c):
    y0 = c * n
    d = np.array([-n[1], n[0]])
    s = math.sqrt(R * R - c * c)
    return y0 - s * d, y0 + s * d


ALT = ("A disc crossed by six lines, two in each of three directions at 60 degrees; one line of each pair is thick "
       "and passes through the center. The sixteen regions carry the sixteen parking functions of length 3, from "
       "111 to 321. The four small triangles near the center are shaded; they carry 111, 112, 121 and 211.")


@figure("d13-zsl-shi", size=(W_IN, 3.3), aspect="equal", alt=ALT)
def shi(c):
    for poly in SHADE:
        c.region([tuple(p) for p in poly])
    for n, c0, braid in LINES:
        p, q = chord(n, c0)
        c.segment(tuple(p), tuple(q), color="accent" if braid else "ink", width=1.4 if braid else 0.7)
    for y, lab, _ in REG:
        c.label(tuple(y), lab, pos="center", size=SIZE, math=False)
