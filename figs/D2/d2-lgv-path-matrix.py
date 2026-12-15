"""D2, Chapter 2, fig:lgv-path-matrix. A small acyclic graph with edge weights and its path matrix.

The graph has the sources a1, a2, a3, the inner vertices v1, v2 and the sinks b1, b2, b3, with ten edges, all of
weight 1 except a2 -> v1 of weight 2. The entry (i, j) of the path matrix is the sum of the weights of the paths from
a_i to b_j. The method: the program lists all paths from each source to each sink, sums their weights, and checks the
matrix ((2, 1, 0), (2, 3, 1), (0, 1, 2)) that the figure prints and its determinant 6. It then lists the families of
three paths that share no vertex, and checks that they all join a_i to b_i and that their weights are 4 and 2, with
the sum 6, as the lemma of Section 2.2 says.
"""

from itertools import permutations, product

from mhb.figlib import FULL, figure, style

POS = {"a1": (0, 2), "a2": (0, 1), "a3": (0, 0), "v1": (1, 1.5), "v2": (1, 0.5),
       "b1": (2, 2), "b2": (2, 1), "b3": (2, 0)}
EDGES = {("a1", "b1"): 1, ("a1", "v1"): 1, ("a2", "v1"): 2, ("a2", "v2"): 1, ("a3", "v2"): 1, ("a3", "b3"): 1,
         ("v1", "b1"): 1, ("v1", "b2"): 1, ("v2", "b2"): 1, ("v2", "b3"): 1}
SRC, SNK = ["a1", "a2", "a3"], ["b1", "b2", "b3"]


def paths(s, t):
    if s == t:
        return [([s], 1)]
    out = []
    for (u, v), w in EDGES.items():
        if u == s:
            out += [([s] + p, w * pw) for p, pw in paths(v, t)]
    return out


M = [[sum(w for _, w in paths(s, t)) for t in SNK] for s in SRC]
assert M == [[2, 1, 0], [2, 3, 1], [0, 1, 2]]


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))


DET = sum(sign(p) * M[0][p[0]] * M[1][p[1]] * M[2][p[2]] for p in permutations(range(3)))
assert DET == 6
WEIGHTS = []
for sigma in permutations(range(3)):
    for fam in product(*[paths(SRC[i], SNK[sigma[i]]) for i in range(3)]):
        vs = [set(p) for p, _ in fam]
        if all(not vs[i] & vs[j] for i in range(3) for j in range(i + 1, 3)):
            assert sigma == (0, 1, 2)
            WEIGHTS.append(fam[0][1] * fam[1][1] * fam[2][1])
assert sorted(WEIGHTS) == [1, 1, 2, 2] and sum(WEIGHTS) == DET

ALT = ("Left: a graph drawn in three columns. The left column has the sources a1, a2, a3, the middle column the "
       "vertices v1, v2, the right column the sinks b1, b2, b3. Arrows go from left to right; the arrow from a2 to "
       "v1 has the weight 2 and the others the weight 1. Right: the 3 by 3 matrix with the rows 2 1 0, 2 3 1, 0 1 2.")

NAMES = {"a1": "a_1", "a2": "a_2", "a3": "a_3", "v1": "v_1", "v2": "v_2", "b1": "b_1", "b2": "b_2", "b3": "b_3"}


@figure("d2-lgv-path-matrix", size=(FULL, 1.55), alt=ALT)
def path_matrix(c):
    s = 1.15
    def at(v):
        return (s * POS[v][0], 0.62 * POS[v][1])
    for (u, v), w in EDGES.items():
        p, q = at(u), at(v)
        dx, dy = q[0] - p[0], q[1] - p[1]
        n = (dx * dx + dy * dy) ** 0.5
        k = 0.11 / n
        col = "accent" if w == 2 else "ink"
        c.arrow((p[0] + k * dx, p[1] + k * dy), (q[0] - k * dx, q[1] - k * dy), color=col, width=style.VECTOR)
        if w == 2:
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), "2", pos="above", color=col, size="footnotesize")
    for v in POS:
        side = "left" if v[0] == "a" else "right" if v[0] == "b" else ("above" if v == "v1" else "below")
        c.point(at(v), NAMES[v], pos=side, r=2.0)
    c.label((4.0, 0.62), r"M = \begin{pmatrix} 2 & 1 & 0 \\ 2 & 3 & 1 \\ 0 & 1 & 2 \end{pmatrix}", pos="center",
            box=(1.7, 0.75))
