"""A8, Chapter 4, fig:ctab-opening. The character table of S_4 beside the cube whose rotations are S_4.

The program builds the 24 rotations of the cube [-1, 1]^3 as the signed permutation matrices of determinant 1,
checks that their action on the four body diagonals is the whole of S_4, and computes the five characters from the
geometry: 1, the sign of the action on the diagonals, (axes through opposite faces that are kept) - 1,
(diagonals kept) - 1, and the trace of the rotation matrix. It checks that these give the table of the book, that
the trace is the last row chi_3' = sgn chi_3, and that the class sizes are 1, 6, 3, 8, 6.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure, tint

ROTS = []
for perm in itertools.permutations(range(3)):
    for signs in itertools.product((1, -1), repeat=3):
        m = np.zeros((3, 3), dtype=int)
        for i in range(3):
            m[i, perm[i]] = signs[i]
        if round(np.linalg.det(m)) == 1:
            ROTS.append(m)
assert len(ROTS) == 24

DIAGS = [np.array(v) for v in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1))]


def on_diagonals(m):
    out = []
    for v in DIAGS:
        w = m @ v
        out.append(next(j for j, u in enumerate(DIAGS) if (w == u).all() or (w == -u).all()))
    return tuple(out)


PERMS = [on_diagonals(m) for m in ROTS]
assert sorted(PERMS) == sorted(itertools.permutations(range(4)))


def cycle_type(p):
    seen, t = set(), []
    for i in range(len(p)):
        n, j = 0, i
        while j not in seen:
            seen.add(j)
            j, n = p[j], n + 1
        if n:
            t.append(n)
    return tuple(sorted(t, reverse=True))


def sign(p):
    return (-1) ** sum(1 for i, j in itertools.combinations(range(len(p)), 2) if p[i] > p[j])


TYPES = [(1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,)]
SIZES = [sum(1 for p in PERMS if cycle_type(p) == t) for t in TYPES]
assert SIZES == [1, 6, 3, 8, 6]
CHARS = [
    lambda m, p: 1,
    lambda m, p: sign(p),
    lambda m, p: sum(1 for i in range(3) if abs(m[i, i]) == 1) - 1,
    lambda m, p: sum(1 for i in range(4) if p[i] == i) - 1,
    lambda m, p: int(np.trace(m)),
]
TABLE = []
for chi in CHARS:
    row = []
    for t in TYPES:
        vals = {chi(m, p) for m, p in zip(ROTS, PERMS) if cycle_type(p) == t}
        assert len(vals) == 1
        row.append(vals.pop())
    TABLE.append(row)
assert TABLE == [[1, 1, 1, 1, 1], [1, -1, 1, 1, -1], [2, 0, 2, -1, 0], [3, 1, -1, 0, -1], [3, -1, -1, 0, 1]]
assert sum(r[0] ** 2 for r in TABLE) == 24

ALT = ("Left: a cube drawn in perspective with its four body diagonals, numbered 1 to 4. Right: the character table "
       "of S 4, with columns for the classes of 1, (1 2), (1 2)(3 4), (1 2 3) and (1 2 3 4) of sizes 1, 6, 3, 8, 6, "
       "and rows 1 = 1, 1, 1, 1, 1; sgn = 1, minus 1, 1, 1, minus 1; chi 2 = 2, 0, 2, minus 1, 0; chi 3 = 3, 1, "
       "minus 1, 0, minus 1; chi 3 prime = 3, minus 1, minus 1, 0, 1. Positive entries are shaded blue and negative "
       "entries brown.")

HEAD = ["1", r"(1\,2)", r"(1\,2)(3\,4)", r"(1\,2\,3)", r"(1\,2\,3\,4)"]
NAMES = ["1", r"\operatorname{sgn}", r"\chi_2", r"\chi_3", r"\chi_3'"]


def project(p, az=math.radians(28), el=math.radians(18)):
    d = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    r = np.array([-math.sin(az), math.cos(az), 0.0])
    u = np.cross(d, r)
    p = np.asarray(p, float)
    return np.array([p @ r, p @ u]), p @ d


@figure("a8-ctab-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    s, o = 1.05, np.array([1.3, 0.0])
    corners = list(itertools.product((-1, 1), repeat=3))
    depth = {v: project(v)[1] for v in corners}
    back = min(corners, key=lambda v: depth[v])
    for a, b in itertools.combinations(corners, 2):
        if sum(x != y for x, y in zip(a, b)) == 1:
            pa, pb = o + s * project(a)[0], o + s * project(b)[0]
            hidden = back in (a, b)
            c.segment(pa, pb, color="muted", width=0.5 if hidden else 0.8, dash="dashed" if hidden else "solid")
    for k, v in enumerate(DIAGS):
        p, q = o + s * project(v)[0], o + s * project(-v)[0]
        c.segment(p, q, color="ink", width=0.5)
        c.point(p, str(k + 1), pos="auto", size="footnotesize")
    x0, cw, rh, top = 3.9, 1.55, 0.52, 1.45
    xs = [x0 + 0.9 + cw * (j + 0.5) for j in range(5)]
    for x, h, n in zip(xs, HEAD, SIZES):
        c.label((x, top), h, pos="center", size="footnotesize")
        c.label((x, top - 0.42), str(n), pos="center", size="scriptsize", color="muted")
    c.text((x0 + 0.45, top - 0.42), "size", pos="center", size="scriptsize", color="muted")
    line = top - 0.7
    c.segment((x0, line), (xs[-1] + cw / 2, line), color="muted", width=0.4)
    c.segment((x0 + 0.9, top + 0.25), (x0 + 0.9, line - rh * 5), color="muted", width=0.4)
    for i, (name, row) in enumerate(zip(NAMES, TABLE)):
        y = line - rh * (i + 0.5)
        c.label((x0 + 0.45, y), name, pos="center", size="footnotesize")
        for x, v in zip(xs, row):
            if v:
                col = "series1" if v > 0 else "series2"
                c.polygon([(x - cw / 2 + 0.06, y - rh / 2 + 0.05), (x + cw / 2 - 0.06, y - rh / 2 + 0.05),
                           (x + cw / 2 - 0.06, y + rh / 2 - 0.05), (x - cw / 2 + 0.06, y + rh / 2 - 0.05)],
                          color=None, fill=tint(col, 0.82), layer=0)
            c.label((x, y), str(v), pos="center", size="footnotesize")
