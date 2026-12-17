"""C3, Chapter 8, fig:spm-graph. A symmetric sparse matrix of order 8 and its graph.

The graph is the cycle 1, 2, ..., 8 with the chord {1, 5}. The program builds the pattern of the matrix from the
edges and checks that it is symmetric, with 8 + 2 * 9 = 26 nonzeros, and that each vertex has as many neighbours as
its row has nonzeros off the diagonal."""

from _spm import draw_graph, matrix_squares, nnz_of_graph, oct_graph, oct_pos
from mhb.figlib import WIDE, figure

G = oct_graph()
N = 8
ENT = {(i, i): "ink" for i in range(N)} | {(i, j): "ink" for i in G for j in G[i]}
assert all((j, i) in ENT for (i, j) in ENT)
assert len(ENT) == nnz_of_graph(G) == 26
assert all(sum(1 for j in range(N) if j != i and (i, j) in ENT) == len(G[i]) for i in range(N))
POS = {v: oct_pos(v) for v in range(N)}

ALT = ("Left: an 8 by 8 grid of squares with black squares on the diagonal, next to the diagonal, in the corners "
       "(1, 8) and (8, 1), and at (1, 5) and (5, 1). Right: eight numbered circles on a circle, joined in order "
       "around it, with one more edge from 1 at the top to 5 at the bottom.")


@figure("c3-spm-graph", size=(WIDE, 1.9), panels=2, share=False, alt=ALT)
def graph(a, b):
    matrix_squares(a, N, ENT)
    a.caption = "the pattern of $A$"
    draw_graph(b, G, POS)
    b.caption = "the graph $G(A)$"
