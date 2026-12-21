"""A8, Chapter 3, fig:chor-opening. The six elements of S_3 in two bases of the plane, with the same traces.

The triangle has the vertex 1 at (0, 1), and r is the rotation through 120 degrees that sends the vertex i to the
vertex r(i). The reflection s_1 fixes the vertex 1 and swaps 2 and 3. The top row gives the matrices A(g) in the
standard basis e_1, e_2, with entries in Q(sqrt 3). The bottom row gives the integer matrices B(g) of Chapter 1 in the
basis v_1, v_2 of vertex vectors. The program checks that A and B are homomorphisms, that B(g) = P^-1 A(g) P with P
the matrix of columns v_1, v_2, and that the traces are 2, -1, -1, 0, 0, 0 in both rows.
"""

import itertools
import math

from mhb.figlib import FULL, figure

R = {1: 2, 2: 3, 3: 1}
S1 = {1: 1, 2: 3, 3: 2}


def mul(g, h):
    return {i: g[h[i]] for i in (1, 2, 3)}


ELEMENTS = [("1", {1: 1, 2: 2, 3: 3}), ("r", R), ("r^2", mul(R, R)), ("s_1", S1), ("s_2", mul(S1, R)),
            ("s_3", mul(R, S1))]
S3 = math.sqrt(3)
VERT = {1: (0.0, 1.0), 2: (-S3 / 2, -0.5), 3: (S3 / 2, -0.5)}
COORD = {1: (1, 0), 2: (0, 1), 3: (-1, -1)}


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def close(a, b):
    return all(abs(a[i][j] - b[i][j]) < 1e-12 for i in range(2) for j in range(2))


def std_matrix(g):
    # the linear map with A v_1 = v_{g(1)} and A v_2 = v_{g(2)}, written in the standard basis
    p = [[VERT[1][0], VERT[2][0]], [VERT[1][1], VERT[2][1]]]
    q = [[VERT[g[1]][0], VERT[g[2]][0]], [VERT[g[1]][1], VERT[g[2]][1]]]
    det = p[0][0] * p[1][1] - p[0][1] * p[1][0]
    pinv = [[p[1][1] / det, -p[0][1] / det], [-p[1][0] / det, p[0][0] / det]]
    return mm(q, pinv)


def vertex_matrix(g):
    return [[COORD[g[1]][0], COORD[g[2]][0]], [COORD[g[1]][1], COORD[g[2]][1]]]


P = [[VERT[1][0], VERT[2][0]], [VERT[1][1], VERT[2][1]]]
for _, g in ELEMENTS:
    a = std_matrix(g)
    for i in (1, 2, 3):  # A(g) moves each vertex to its image, so the vertex 3 too
        x = a[0][0] * VERT[i][0] + a[0][1] * VERT[i][1]
        y = a[1][0] * VERT[i][0] + a[1][1] * VERT[i][1]
        assert abs(x - VERT[g[i]][0]) < 1e-12 and abs(y - VERT[g[i]][1]) < 1e-12
    assert close(mm(P, vertex_matrix(g)), mm(a, P))
for (_, g), (_, h) in itertools.product(ELEMENTS, repeat=2):
    assert close(std_matrix(mul(g, h)), mm(std_matrix(g), std_matrix(h)))
    assert vertex_matrix(mul(g, h)) == mm(vertex_matrix(g), vertex_matrix(h))
c120 = math.cos(2 * math.pi / 3)
s120 = math.sin(2 * math.pi / 3)
assert close(std_matrix(R), [[c120, -s120], [s120, c120]])
assert close(std_matrix(S1), [[-1, 0], [0, 1]])
TRACES = [2, -1, -1, 0, 0, 0]
assert [round(std_matrix(g)[0][0] + std_matrix(g)[1][1], 12) for _, g in ELEMENTS] == TRACES
assert [vertex_matrix(g)[0][0] + vertex_matrix(g)[1][1] for _, g in ELEMENTS] == TRACES
TEXT = {"r": [[0, -1], [1, -1]], "r^2": [[-1, 1], [-1, 0]], "s_1": [[1, -1], [0, -1]], "s_2": [[-1, 0], [-1, 1]],
        "s_3": [[0, 1], [1, 0]]}
for name, g in ELEMENTS[1:]:
    assert vertex_matrix(g) == TEXT[name], name

ALT = ("Two rows of six two by two matrices, one column for each element 1, r, r squared, s 1, s 2, s 3 of S 3. Top: "
       "the matrices in the standard basis, written as one half times a matrix with entries 0, 1, minus 1 and plus or minus root 3 when they are not integers. Bottom: the "
       "integer matrices in the basis of two vertex vectors. Under each column stands the common trace: 2, minus 1, "
       "minus 1, 0, 0, 0.")

def entry(x):
    """An entry 0, 1, -1, 2, -2, sqrt 3 or -sqrt 3 as TeX."""
    for v in (0, 1, -1, 2, -2):
        if abs(x - v) < 1e-12:
            return str(v)
    assert abs(abs(x) - S3) < 1e-12, x
    return r"\sqrt{3}" if x > 0 else r"-\sqrt{3}"


def tex(m, f=str):
    return (r"\begin{pmatrix} " + f"{f(m[0][0])} & {f(m[0][1])}" + r" \\ " + f"{f(m[1][0])} & {f(m[1][1])}"
            + r" \end{pmatrix}")


def std_tex(m):
    """The standard matrix, with the factor 1/2 in front when an entry is not an integer."""
    if all(abs(x - round(x)) < 1e-12 for row in m for x in row):
        return tex(m, entry)
    return r"\tfrac{1}{2}" + tex([[2 * x for x in row] for row in m], entry)


@figure("a8-chor-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    c.text((-1.15, 0.9), "standard", pos="center", size="scriptsize", color="muted")
    c.text((-1.15, -0.25), "vertex", pos="center", size="scriptsize", color="muted")
    for k, (name, g) in enumerate(ELEMENTS):
        x0 = 2.25 * k + 0.4
        c.label((x0, 1.75), name, pos="center", size="small")
        c.label((x0, 0.9), std_tex(std_matrix(g)), pos="center", size="footnotesize", box=(1.85, 0.8))
        c.label((x0, -0.25), tex(vertex_matrix(g)), pos="center", size="footnotesize", box=(1.3, 0.8))
        c.label((x0, -1.05), rf"\operatorname{{tr}} = {TRACES[k]}", pos="center", size="scriptsize", color="accent")
