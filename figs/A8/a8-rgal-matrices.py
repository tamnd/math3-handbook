"""A8, Chapter 1, fig:rgal-matrices. The six elements of S_3 as permutation matrices and as matrices in the basis
v_1, v_2.

An element is a permutation g of the vertices 1, 2, 3. The permutation matrix P(g) has P(g) e_i = e_{g(i)}. The
vectors v_1, v_2, v_3 from the center to the vertices have v_3 = -v_1 - v_2, so the matrix of g in the basis v_1, v_2
has as column j the coordinates of v_{g(j)}. The program checks that both maps are homomorphisms, that the second
gives the five integer matrices of the text, and that the traces are 3, 0, 0, 1, 1, 1 and 2, -1, -1, 0, 0, 0.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

R = {1: 2, 2: 3, 3: 1}
S1 = {1: 1, 2: 3, 3: 2}


def mul(g, h):
    return {i: g[h[i]] for i in (1, 2, 3)}


ELEMENTS = [("1", {1: 1, 2: 2, 3: 3}), ("r", R), ("r^2", mul(R, R)), ("s_1", S1), ("s_2", mul(S1, R)),
            ("s_3", mul(R, S1))]
COORD = {1: (1, 0), 2: (0, 1), 3: (-1, -1)}


def perm_matrix(g):
    m = np.zeros((3, 3), int)
    for i in (1, 2, 3):
        m[g[i] - 1, i - 1] = 1
    return m


def vertex_matrix(g):
    return np.array([COORD[g[1]], COORD[g[2]]], int).T


for (_, g), (_, h) in itertools.product(ELEMENTS, repeat=2):
    assert (perm_matrix(mul(g, h)) == perm_matrix(g) @ perm_matrix(h)).all()
    assert (vertex_matrix(mul(g, h)) == vertex_matrix(g) @ vertex_matrix(h)).all()
TEXT = {"r": [[0, -1], [1, -1]], "r^2": [[-1, 1], [-1, 0]], "s_1": [[1, -1], [0, -1]], "s_2": [[-1, 0], [-1, 1]],
        "s_3": [[0, 1], [1, 0]]}
for name, g in ELEMENTS[1:]:
    assert (vertex_matrix(g) == np.array(TEXT[name])).all(), name
assert [int(np.trace(perm_matrix(g))) for _, g in ELEMENTS] == [3, 0, 0, 1, 1, 1]
assert [int(np.trace(vertex_matrix(g))) for _, g in ELEMENTS] == [2, -1, -1, 0, 0, 0]

ALT = ("Two rows of six. Top: the three by three permutation matrices of 1, r, r squared, s 1, s 2 and s 3, drawn as "
       "grids with a filled square for each entry 1, with traces 3, 0, 0, 1, 1, 1. Bottom: the two by two matrices in "
       "the basis v 1, v 2, with traces 2, minus 1, minus 1, 0, 0, 0.")


def tex(m):
    return (r"\begin{pmatrix} " + f"{m[0, 0]} & {m[0, 1]}" + r" \\ " + f"{m[1, 0]} & {m[1, 1]}"
            + r" \end{pmatrix}")


@figure("a8-rgal-matrices", size=(FULL, 2.2), alt=ALT)
def matrices(c):
    h = 0.3
    for k, (name, g) in enumerate(ELEMENTS):
        x0 = 2.25 * k
        c.label((x0, 1.45), name, pos="center", size="small")
        p = perm_matrix(g)
        for i in range(4):
            c.segment((x0 - 1.5 * h + i * h, 1.15), (x0 - 1.5 * h + i * h, 1.15 - 3 * h), color="muted", width=0.4)
            c.segment((x0 - 1.5 * h, 1.15 - i * h), (x0 + 1.5 * h, 1.15 - i * h), color="muted", width=0.4)
        for row, col in zip(*np.nonzero(p)):
            x, y = x0 - 1.5 * h + col * h, 1.15 - row * h
            c.polygon([(x + 0.04, y - 0.04), (x + h - 0.04, y - 0.04), (x + h - 0.04, y - h + 0.04),
                       (x + 0.04, y - h + 0.04)], fill="accent", color="accent", width=0.4)
        c.label((x0, -0.05), rf"\operatorname{{tr}} = {int(np.trace(p))}", pos="center", size="scriptsize")
        m = vertex_matrix(g)
        c.label((x0, -0.85), tex(m), pos="center", size="footnotesize", box=(1.3, 0.8))
        c.label((x0, -1.6), rf"\operatorname{{tr}} = {int(np.trace(m))}", pos="center", size="scriptsize")
