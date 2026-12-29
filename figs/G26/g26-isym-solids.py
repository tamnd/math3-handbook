"""G26, Chapter 8, fig:isym-solids. The five regular solids and the ball with the quotient S^3 / (36 pi V^2).

The program builds the corners of each solid, finds its faces as the planes through three corners with all
corners on one side, scales it to the edge 1, and computes S and V from the faces. It checks the quotients 3.3080,
1.9099, 1.6540, 1.3250 and 1.2066 of the table in Section 8.1. For the drawing each solid is scaled to the
circumradius 1.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure

PHI = (1 + math.sqrt(5)) / 2


def cyc(p):
    x, y, z = p
    return [(x, y, z), (z, x, y), (y, z, x)]


def signs(p):
    out = set()
    for s in itertools.product((1, -1), repeat=3):
        out.add(tuple(float(si * pi) for si, pi in zip(s, p)))
    return out


TETRA = [(0.0, 0.0, 1.0)] + [(math.sqrt(8) / 3 * math.cos(math.radians(15 + 120 * k)),
                              math.sqrt(8) / 3 * math.sin(math.radians(15 + 120 * k)), -1 / 3) for k in range(3)]
CUBE = sorted(signs((1, 1, 1)))
OCTA = sorted(set(q for s in signs((1, 0, 0)) for q in cyc(s)))
ICOSA = sorted(set(q for s in signs((0, 1, PHI)) for q in cyc(s)))
DODECA = sorted(set(CUBE) | set(q for s in signs((0, 1 / PHI, PHI)) for q in cyc(s)))
CORNERS = [np.array(c, float) for c in (TETRA, CUBE, OCTA, DODECA, ICOSA)]
assert [len(c) for c in CORNERS] == [4, 8, 6, 20, 12]


def faces(V):
    found = []
    for i, j, k in itertools.combinations(range(len(V)), 3):
        n = np.cross(V[j] - V[i], V[k] - V[i])
        if np.linalg.norm(n) < 1e-9:
            continue
        n = n / np.linalg.norm(n)
        d = V @ n - V[i] @ n
        if d.max() > 1e-9:
            n, d = -n, -d
        if d.max() > 1e-9:
            continue
        on = tuple(sorted(np.nonzero(np.abs(d) < 1e-9)[0]))
        if on not in [f[0] for f in found]:
            found.append((on, n))
    out = []
    for on, n in found:
        P = V[list(on)]
        c = P.mean(axis=0)
        e1 = P[0] - c
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(n, e1)
        ang = [math.atan2((p - c) @ e2, (p - c) @ e1) for p in P]
        out.append((P[np.argsort(ang)], n))
    return out


def poly_area(P):
    c = P.mean(axis=0)
    return 0.5 * sum(np.linalg.norm(np.cross(P[i] - c, P[(i + 1) % len(P)] - c)) for i in range(len(P)))


FACES, QUOT = [], []
for V in CORNERS:
    F = faces(V)
    edge = min(np.linalg.norm(p - q) for p, q in itertools.combinations(V, 2))
    S = sum(poly_area(P) for P, _ in F) / edge ** 2
    vol = sum(poly_area(P) * (P[0] @ n) / 3 for P, n in F) / edge ** 3
    QUOT.append(S ** 3 / (36 * math.pi * vol ** 2))
    R = np.linalg.norm(V[0])
    FACES.append([P / R for P, _ in F])
assert [len(F) for F in FACES] == [4, 6, 8, 12, 20]
assert np.allclose(QUOT, [3.3080, 1.9099, 1.6540, 1.3250, 1.2066], atol=5e-5)
TEXT = ["%.4f" % q for q in QUOT] + ["1"]
assert TEXT == ["3.3080", "1.9099", "1.6540", "1.3250", "1.2066", "1"]

ALT = ("Six solids in a row, each drawn in space: a regular tetrahedron, a cube, a regular octahedron, a regular "
       "dodecahedron, a regular icosahedron and a ball. Under each is its quotient: 3.3080, 1.9099, 1.6540, 1.3250, "
       "1.2066 and 1. The quotient falls as the solid gets rounder.")


@figure("g26-isym-solids", size=(FULL, 1.25), panels=6, share=True, view=(-60.0, 18.0), alt=ALT)
def solids(*axes):
    for ax, F, t in zip(axes, FACES + [None], TEXT):
        ax.view(-1.05, 1.05, -1.5, 1.05)
        if F is None:
            circ = [(math.cos(2 * math.pi * k / 180), math.sin(2 * math.pi * k / 180)) for k in range(180)]
            ax.region(circ, color="accent", k=0.45, edge="ink")
            cam = ax.camera
            eq = [(math.cos(2 * math.pi * k / 180), math.sin(2 * math.pi * k / 180), 0.0) for k in range(181)]
            front = [cam.depth(p) >= 0 for p in eq]
            start = 0
            for k in range(1, 182):
                if k == 181 or front[k] != front[start]:
                    run = [tuple(cam.project(p)) for p in eq[start:min(k + 1, 181)]]
                    ax.path(run, color="muted", width=0.4, dash="solid" if front[start] else "dashed")
                    start = k
        else:
            for P in F:
                ax.polygon3(P, fill="accent", k=0.55, opacity=0.85, edge="ink", width=0.5)
        ax.label((0.0, -1.3), t, pos="center", size="footnotesize")
