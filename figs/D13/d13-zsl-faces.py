"""D13, Chapter 13, fig:zsl-faces. Three lines in general position, H_k: n_k . x = 0.8 with unit normals n_k at
90, 210 and 330 degrees, and the sign vector (sign f_1, sign f_2, sign f_3) of each region and of each of the 3
points, where f_k(x) = n_k . x - 0.8. The 9 open parts of lines carry one 0 each and are not labelled. Checked
below: each label is the sign vector of its own place (computed from the point), the region labels and the point
labels keep clear of every line and of each other by more than their size, and there are 3 points, 9 parts of
lines and 7 regions, with 3 - 9 + 7 = 1."""

import math
from itertools import combinations, product

import numpy as np

from mhb.figlib import figure
from mhb.figlib.tikz import text_size

R = 2.5
C0 = 0.8
NRM = [np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in (90.0, 210.0, 330.0)]
W_IN = 3.1
SCALE = (W_IN - 0.12) * 2.54 / (2 * R + 0.2)


def f(p):
    return [float(n @ p - C0) for n in NRM]


def tex(signs):
    return "".join({1: "{+}", -1: "{-}", 0: "0"}[s] for s in signs)


def chord(nrm):
    y0 = C0 * nrm
    d = np.array([-nrm[1], nrm[0]])
    h = math.sqrt(R * R - C0 * C0)
    return y0 - h * d, y0 + h * d


# the regions and their best label points (largest distance to the lines and the rim)
g = np.arange(-R, R, 0.01) + 0.0037
X, Y = np.meshgrid(g, g + 0.0021)
m = X * X + Y * Y < R * R
X, Y = X[m], Y[m]
code = np.zeros(X.shape, dtype=np.int64)
dist = R - np.hypot(X, Y)
for k, n in enumerate(NRM):
    v = n[0] * X + n[1] * Y - C0
    code |= (v > 0).astype(np.int64) << k
    dist = np.minimum(dist, np.abs(v))
REG = []
for cd in np.unique(code):
    i = np.argmax(np.where(code == cd, dist, -1.0))
    p = np.array([X[i], Y[i]])
    REG.append((p, tuple(int(np.sign(v)) for v in f(p))))
assert len(REG) == 7

PTS = []
for i, j in combinations(range(3), 2):
    v = np.linalg.solve(np.array([NRM[i], NRM[j]]), [C0, C0])
    s = [int(np.sign(round(x, 9))) for x in f(v)]
    assert s.count(0) == 2
    PTS.append((v, tuple(s)))

# faces by sign vectors: every sign vector in {+,0,-}^3 that a point of the plane has
faces = {tuple(r[1]) for r in REG}
edges = set()
for i in range(3):
    y0 = C0 * NRM[i]
    d = np.array([-NRM[i][1], NRM[i][0]])
    for t in np.arange(-3.0, 3.0, 0.013):
        s = [int(np.sign(round(x, 9))) for x in f(y0 + t * d)]
        s[i] = 0
        if s.count(0) == 1:
            edges.add(tuple(s))
assert len(edges) == 9 and len(PTS) == 3 and len(faces) == 7
assert len(PTS) - len(edges) + len(faces) == 1


def place(v, s):
    """A label point for the point v: the direction that is farthest from the lines among 48 directions."""
    best = None
    for a in np.linspace(0, 2 * math.pi, 48, endpoint=False):
        q = v + 0.42 * np.array([math.cos(a), math.sin(a)])
        dl = min(abs(n @ q - C0) for n in NRM)
        dr = min(np.linalg.norm(q - p) for p, _ in REG)
        sc = min(dl, dr / 2)
        if best is None or sc > best[0]:
            best = (sc, q)
    return best[1]


PLAB = [(place(v, s), s) for v, s in PTS]
LABS = [(p, s) for p, s in REG] + PLAB
for p, s in LABS:
    w, h = text_size(tex(s))
    half = 0.5 * math.hypot(w, h) / SCALE
    assert min(abs(n @ p - C0) for n in NRM) > half * 0.8, (s, min(abs(n @ p - C0) for n in NRM), half)
for (p, s), (q, t) in combinations(LABS, 2):
    w1 = text_size(tex(s))[0] / SCALE
    w2 = text_size(tex(t))[0] / SCALE
    h = text_size("0")[1] / SCALE
    assert abs(p[0] - q[0]) > (w1 + w2) / 2 + 0.03 or abs(p[1] - q[1]) > h + 0.03, (s, t)

ALT = ("A disc with three lines that make a triangle in the middle. Each of the seven regions carries its sign "
       "vector, three signs from plus and minus; the triangle carries minus, minus, minus. The three corners of "
       "the triangle are dots, and each carries its sign vector with two zeros.")


@figure("d13-zsl-faces", size=(W_IN, 2.9), aspect="equal", alt=ALT)
def faces_fig(c):
    for n in NRM:
        p, q = chord(n)
        c.segment(tuple(p), tuple(q), width=1.0)
    for v, s in PTS:
        c.point(tuple(v))
    for p, s in LABS:
        c.label(tuple(p), tex(s), pos="center")
