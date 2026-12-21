"""A8, Chapter 4, fig:ctab-icosahedron. The icosahedron with an axis through vertices, faces and edges.

The program builds the twelve vertices (0, +-1, +-phi) and their cyclic shifts, the 30 edges of length 2 and the 20
faces, and the 60 rotations that map the vertex set to itself (as products of two generators, closed under
products). It checks that there are 6 vertex axes, 10 face axes and 15 edge axes, that the rotations fall into
1 + 24 + 20 + 15, and that the trace 1 + 2 cos(theta) of a rotation by theta is 3, phi or 1 - phi (12 each), 0 and
-1, the values of the character of degree 3 of A_5.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

PHI = (1 + math.sqrt(5)) / 2
V = []
for a, b in itertools.product((1, -1), repeat=2):
    for k in range(3):
        v = [0.0, a * 1.0, b * PHI]
        V.append(np.array(v[-k:] + v[:-k]))
assert len(V) == 12
EDGES = [(i, j) for i, j in itertools.combinations(range(12), 2) if abs(np.linalg.norm(V[i] - V[j]) - 2) < 1e-9]
FACES = [f for f in itertools.combinations(range(12), 3)
         if all((min(a, b), max(a, b)) in EDGES for a, b in itertools.combinations(f, 2))]
assert len(EDGES) == 30 and len(FACES) == 20


def rot(axis, t):
    a = np.asarray(axis, float) / np.linalg.norm(axis)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K


def key(m):
    return tuple(np.round(m, 6).ravel())


GROUP = {key(np.eye(3)): np.eye(3)}
gens = [rot(V[0], 2 * math.pi / 5), rot(sum(V[i] for i in FACES[0]), 2 * math.pi / 3)]
while True:
    new = dict(GROUP)
    for m in list(GROUP.values()):
        for g in gens:
            new.setdefault(key(g @ m), g @ m)
    if len(new) == len(GROUP):
        break
    GROUP = new
assert len(GROUP) == 60
for m in GROUP.values():
    assert all(any(np.allclose(m @ v, w) for w in V) for v in V)
TRACES = sorted(round(float(np.trace(m)), 6) for m in GROUP.values())
counts = {t: TRACES.count(t) for t in set(TRACES)}
assert counts == {3.0: 1, round(PHI, 6): 12, round(1 - PHI, 6): 12, 0.0: 20, -1.0: 15}
for t, n in ((2 * math.pi / 5, PHI), (4 * math.pi / 5, 1 - PHI), (2 * math.pi / 3, 0), (math.pi, -1)):
    assert math.isclose(1 + 2 * math.cos(t), n, abs_tol=1e-12)

ALT = ("Left: an icosahedron drawn in perspective, hidden edges dashed, with three axes through its center: one "
       "through two opposite vertices (blue), one through the centers of two opposite faces (brown) and one through "
       "the midpoints of two opposite edges (green). Right: a table of the rotations: about the 6 vertex axes by "
       "2 pi over 5, 12 rotations with trace phi, and by 4 pi over 5, 12 rotations with trace 1 minus phi; about the "
       "10 face axes by 2 pi over 3, 20 rotations with trace 0; about the 15 edge axes by pi, 15 rotations with "
       "trace minus 1.")

AZ, EL = math.radians(22), math.radians(14)
D = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
RIGHT = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
UP = np.cross(D, RIGHT)


def P(p, s=0.62, o=(1.4, 0.0)):
    p = np.asarray(p, float)
    return (o[0] + s * p @ RIGHT, o[1] + s * p @ UP)


ROWS = [("vertex", 6, r"2\pi/5", 12, r"\varphi", "series1"), ("vertex", 6, r"4\pi/5", 12, r"1-\varphi", "series1"),
        ("face", 10, r"2\pi/3", 20, "0", "series2"), ("edge", 15, r"\pi", 15, "-1", "series3")]


@figure("a8-ctab-icosahedron", size=(FULL, 2.5), alt=ALT)
def icosahedron(c):
    front = set()
    for f in FACES:
        a, b, cc = (V[i] for i in f)
        n = np.cross(b - a, cc - a)
        if n @ (a + b + cc) < 0:
            n = -n
        if n @ D > 0:
            front |= {(min(x, y), max(x, y)) for x, y in itertools.combinations(f, 2)}
    for i, j in EDGES:
        vis = (i, j) in front
        c.segment(P(V[i]), P(V[j]), color="ink" if vis else "muted", width=0.6 if vis else 0.4,
                  dash="solid" if vis else "dashed")
    def screen(u):
        q = np.array([u @ RIGHT, u @ UP])
        return q / np.linalg.norm(q), np.linalg.norm(q)

    def unit(v):
        return v / np.linalg.norm(v)

    va = unit(V[0])

    def spread(u):
        d, n = screen(u)
        return n * (1 - abs(d @ screen(va)[0]))

    fa = max((unit(sum(V[i] for i in f)) for f in FACES), key=spread)
    ea = max((unit(V[i] + V[j]) for i, j in EDGES), key=lambda u: spread(u) * (1 - abs(screen(u)[0] @ screen(fa)[0])))
    axes = [(va, "series1", "solid"), (fa, "series2", "dashed"), (ea, "series3", "dotted")]
    for u, col, dash in axes:
        c.segment(P(-2.6 * u), P(2.6 * u), color=col, width=0.9, dash=dash)
    x0, top, rh = 4.6, 1.3, 0.42
    heads = ["axis", "number", "angle", "rotations", r"1+2\cos\theta"]
    xs = [x0, x0 + 1.3, x0 + 2.5, x0 + 3.8, x0 + 5.3]
    for x, h in zip(xs, heads):
        if h.startswith("1"):
            c.label((x, top), h, pos="center", size="scriptsize", color="muted")
        else:
            c.text((x, top), h, pos="center", size="scriptsize", color="muted")
    c.segment((x0 - 0.6, top - 0.25), (xs[-1] + 0.8, top - 0.25), color="muted", width=0.4)
    for i, (name, n, ang, cnt, tr, col) in enumerate(ROWS):
        y = top - 0.25 - rh * (i + 0.6)
        c.segment((x0 - 0.65, y), (x0 - 0.2, y), color=col, width=1.0,
                  dash={"series1": "solid", "series2": "dashed", "series3": "dotted"}[col])
        c.text((x0 + 0.15, y), name, pos="center", size="footnotesize")
        c.label((xs[1], y), str(n), pos="center", size="footnotesize")
        c.label((xs[2], y), ang, pos="center", size="footnotesize")
        c.label((xs[3], y), str(cnt), pos="center", size="footnotesize")
        c.label((xs[4], y), tr, pos="center", size="footnotesize")
