"""N10, Chapter 8, fig:symb-graphs. The graphs of two subshifts of finite type: the golden mean shift, with the
matrix GOLDEN, and the shift of the 3 by 3 matrix THREE of n10symb.

A vertex is a symbol, and there is an edge from i to j when A[i][j] = 1, that is when j may follow i. The allowed
sequences are the walks in the graph. The program checks that the graphs drawn have exactly the edges of the
matrices, that both matrices are irreducible and primitive (a power is positive), and the characteristic
polynomials t^2 - t - 1 and t^3 - t^2 - 1 through the traces of the powers.
"""

from n10symb import GOLDEN, THREE, draw_digraph, power, trace

from mhb.figlib import FULL, figure

G_EDGES = [(0, 0, 180), (0, 1, 0.25), (1, 0, 0.25)]
T_EDGES = [(0, 0, 180), (0, 1, 0.12), (1, 2, 0.12), (2, 0, 0.12)]
for a, edges in ((GOLDEN, G_EDGES), (THREE, T_EDGES)):
    drawn = {(i, j) for i, j, _ in edges}
    assert drawn == {(i, j) for i in range(len(a)) for j in range(len(a)) if a[i][j]}
    assert all(x > 0 for row in power(a, len(a) ** 2) for x in row)
assert [trace(GOLDEN, n) for n in range(1, 8)] == [1, 3, 4, 7, 11, 18, 29]
p = [3] + [trace(THREE, n) for n in range(1, 12)]
assert p[1:3] == [1, 1] and all(p[n] == p[n - 1] + p[n - 3] for n in range(3, 12))

ALT = ("Two directed graphs. Left: two circles, 0 and 1, with a loop at 0 and one arrow each way between 0 and 1; "
       "below it the matrix with rows 1 1 and 1 0. Right: three circles, 0, 1 and 2, in a triangle, with a loop "
       "at 0 and arrows from 0 to 1, from 1 to 2 and from 2 to 0; below it the matrix with rows 1 1 0, 0 0 1 and "
       "1 0 0.")


@figure("n10-symb-graphs", size=(FULL, 1.9), panels=2, share=True, alt=ALT)
def graphs(a, b):
    a.view(-0.9, 1.9, -1.15, 0.75)
    draw_digraph(a, [(0, 0), (1.3, 0)], G_EDGES)
    a.label((0.65, -0.85), r"A = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}", size="footnotesize",
            box=(2.0, 0.8))
    b.view(-0.9, 2.0, -1.15, 1.45)
    draw_digraph(b, [(0, 0), (1.3, 0), (0.65, 1.1)], T_EDGES)
    b.label((0.65, -0.85), r"B = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{pmatrix}",
            size="footnotesize", box=(2.4, 1.1))
