"""A8, Chapter 10, fig:fsi-indicator-tables. Five character tables, the squaring map, and the indicators.

For each of S_3, D_4, Q_8, A_4 and A_5 the program builds the group (permutations, or the matrices sigma for Q_8),
finds its conjugacy classes, checks that the class representatives of the figure meet each class once, and finds the
class of g^2 for each column. It checks that the rows of the table are orthonormal and that their degrees have
squares summing to |G|. Then it computes nu(chi) = (1/|G|) sum_C |C| chi(g_C^2) for each row and checks the column
nu of the figure.
"""

import cmath
import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure


def pmul(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def perms(n, even_only=False):
    out = []
    for p in itertools.permutations(range(n)):
        inv = sum(1 for a in range(n) for b in range(a + 1, n) if p[a] > p[b])
        if not even_only or inv % 2 == 0:
            out.append(p)
    return out


def cyc(n, *cycles):
    p = list(range(n))
    for cy in cycles:
        for a, b in zip(cy, cy[1:] + cy[:1]):
            p[a - 1] = b - 1
    return tuple(p)


def classes(G, mul, inv):
    out = []
    for g in G:
        if not any(g in C for C in out):
            out.append(frozenset(mul(mul(h, g), inv(h)) for h in G))
    return out


W = cmath.exp(2j * math.pi / 3)
PHI = (1 + math.sqrt(5)) / 2
VAL = {"\\omega": W, "\\omega^2": W * W, "\\varphi": PHI, "\\varphi'": 1 - PHI}


def val(s):
    return VAL[s] if s in VAL else int(s)


def pinv(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def q8():
    def key(m):
        return tuple(np.round(m.ravel(), 9))

    si, sj = np.array([[1j, 0], [0, -1j]]), np.array([[0, 1], [-1, 0]], dtype=complex)
    e = np.eye(2, dtype=complex)
    elems = {key(e): e}
    while True:
        new = dict(elems)
        for a in elems.values():
            for b in (si, sj):
                new[key(a @ b)] = a @ b
        if len(new) == len(elems):
            break
        elems = new
    G = list(elems)
    mul = lambda a, b: key(elems[a] @ elems[b])  # noqa: E731
    inv = lambda a: key(np.linalg.inv(elems[a]))  # noqa: E731
    reps = [key(e), key(-e), key(si), key(sj), key(si @ sj)]
    return G, mul, inv, reps


def d4():
    r, s = (1, 2, 3, 0), (3, 2, 1, 0)
    G = {(0, 1, 2, 3)}
    while True:
        new = G | {pmul(a, b) for a in G for b in (r, s)}
        if new == G:
            break
        G = new
    return list(G), pmul, pinv, [(0, 1, 2, 3), pmul(r, r), r, s, pmul(r, s)]


S3 = (perms(3), pmul, pinv, [cyc(3), cyc(3, (1, 2)), cyc(3, (1, 2, 3))])
A4 = (perms(4, True), pmul, pinv, [cyc(4), cyc(4, (1, 2), (3, 4)), cyc(4, (1, 2, 3)), cyc(4, (1, 3, 2))])
A5 = (perms(5, True), pmul, pinv,
      [cyc(5), cyc(5, (1, 2), (3, 4)), cyc(5, (1, 2, 3)), cyc(5, (1, 2, 3, 4, 5)), cyc(5, (1, 3, 5, 2, 4))])

TABLES = [
    ("S_3", S3, ["1", "(1\\,2)", "(1\\,2\\,3)"],
     [["1", "1", "1"], ["1", "-1", "1"], ["2", "0", "-1"]], [1, 1, 1]),
    ("D_4", d4(), ["1", "r^2", "r", "s", "rs"],
     [["1"] * 5, ["1", "1", "1", "-1", "-1"], ["1", "1", "-1", "1", "-1"], ["1", "1", "-1", "-1", "1"],
      ["2", "-2", "0", "0", "0"]], [1, 1, 1, 1, 1]),
    ("Q_8", q8(), ["1", "-1", "i", "j", "k"],
     [["1"] * 5, ["1", "1", "1", "-1", "-1"], ["1", "1", "-1", "1", "-1"], ["1", "1", "-1", "-1", "1"],
      ["2", "-2", "0", "0", "0"]], [1, 1, 1, 1, -1]),
    ("A_4", A4, ["1", "(1\\,2)(3\\,4)", "(1\\,2\\,3)", "(1\\,3\\,2)"],
     [["1"] * 4, ["1", "1", "\\omega", "\\omega^2"], ["1", "1", "\\omega^2", "\\omega"], ["3", "-1", "0", "0"]],
     [1, 0, 0, 1]),
    ("A_5", A5, ["1", "(1\\,2)(3\\,4)", "(1\\,2\\,3)", "(1\\,2\\,3\\,4\\,5)", "(1\\,3\\,5\\,2\\,4)"],
     [["1"] * 5, ["3", "-1", "0", "\\varphi", "\\varphi'"], ["3", "-1", "0", "\\varphi'", "\\varphi"],
      ["4", "0", "1", "-1", "-1"], ["5", "1", "-1", "0", "0"]], [1, 1, 1, 1, 1]),
]

SQUARES = []
for name, (G, mul, inv, reps), heads, rows, nus in TABLES:
    cls = classes(G, mul, inv)
    col = [next(i for i, C in enumerate(cls) if r in C) for r in reps]
    assert sorted(col) == list(range(len(cls))) == list(range(len(heads))), name
    sizes = [len(cls[i]) for i in col]
    sq = [col.index(next(i for i, C in enumerate(cls) if mul(r, r) in C)) for r in reps]
    SQUARES.append(sq)
    X = [[val(v) for v in row] for row in rows]
    for a, b in itertools.product(range(len(X)), repeat=2):
        ip = sum(s * x * complex(y).conjugate() for s, x, y in zip(sizes, X[a], X[b])) / len(G)
        assert abs(ip - (1 if a == b else 0)) < 1e-9, (name, a, b)
    assert sum(row[0] ** 2 for row in X) == len(G)
    for row, n in zip(X, nus):
        got = sum(s * row[sq[j]] for j, s in enumerate(sizes)) / len(G)
        assert abs(got - n) < 1e-9, (name, row, got)
assert SQUARES[0] == [0, 0, 2] and SQUARES[2] == [0, 0, 1, 1, 1] and SQUARES[3] == [0, 0, 3, 2]
assert SQUARES[4] == [0, 0, 2, 4, 3]

ALT = ("Five character tables, each with a row g squared under the class heads that names the class of the square, "
       "and a column nu on the right. S 3, D 4: every nu is 1. Q 8: nu is 1, 1, 1, 1 and minus 1 for the character "
       "of degree 2. A 4: nu is 1, 0, 0, 1; the two characters with omega have nu = 0. A 5: every nu is 1, with "
       "the entries phi and phi prime in the two characters of degree 3.")


def table(c, x0, ytop, name, heads, sq, rows, nus, cw):
    rh = 0.4
    c.label((x0 + 0.25 + cw * len(heads) / 2, ytop), name, pos="center", size="footnotesize")
    y1, y2 = ytop - 0.45, ytop - 0.85
    xs = [x0 + 0.55 + cw * (j + 0.5) for j in range(len(heads))]
    xn = xs[-1] + cw / 2 + 0.35
    c.label((x0 + 0.2, y2), "g^2", pos="center", size="scriptsize", color="muted")
    for x, h, s in zip(xs, heads, sq):
        c.label((x, y1), h, pos="center", size="scriptsize")
        c.label((x, y2), heads[s], pos="center", size="scriptsize", color="muted")
    c.label((xn, y1), "\\nu", pos="center", size="footnotesize")
    line = y2 - 0.25
    c.segment((x0 + 0.5, line), (xn + 0.3, line), color="muted", width=0.4)
    c.segment((xn - 0.3, line + 0.1), (xn - 0.3, line - rh * len(rows)), color="muted", width=0.4)
    for i, (row, n) in enumerate(zip(rows, nus)):
        y = line - rh * (i + 0.5)
        for x, v in zip(xs, row):
            c.label((x, y), v, pos="center", size="scriptsize")
        c.label((xn, y), str(n), pos="center", size="scriptsize", color="accent")


@figure("a8-fsi-indicator-tables", size=(FULL, 3.2), alt=ALT)
def tables(c):
    places = [(0.0, 0.0, 0.66), (3.45, 0.0, 0.66), (8.25, 0.0, 0.66), (0.0, -3.65, 1.05), (6.0, -3.65, 1.25)]
    for (x0, yt, cw), (name, _, heads, rows, nus), sq in zip(places, TABLES, SQUARES):
        table(c, x0, yt, name, heads, sq, rows, nus, cw)
