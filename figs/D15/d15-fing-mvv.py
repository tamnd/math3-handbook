"""D15, Chapter 4, fig:fing-mvv. The test of line 5 of alg:fing-mvv on K_{3,3} with the weights of ex:fing-mvv-k33.

The program forms B with B_ij = 2^w(ij), computes det B and its nine minors exactly, checks det B = 119211008 =
2^10 * 116417, the minors of the example, and the exponents of 2 in |det B^(ij)| 2^w(ij). Exactly the three cells of
the diagonal have the exponent W = 10, and they are the edges of the matching of minimum weight.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style

W = [[3, 7, 12], [5, 1, 9], [11, 4, 6]]
B = [[2 ** W[i][j] for j in range(3)] for i in range(3)]


def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([row[:j] + row[j + 1:] for row in m[1:]]) for j in range(n))


def v2(x):
    return (x & -x).bit_length() - 1


D = det(B)
assert D == 119211008 == 2**10 * 116417
WMIN = v2(D)
MINORS = [[det([row[:j] + row[j + 1:] for k, row in enumerate(B) if k != i]) for j in range(3)] for i in range(3)]
assert MINORS == [[-8064, -1046528, -3584], [-57344, -8388096, -262016], [57344, -126976, -4080]]
EXP = [[v2(abs(MINORS[i][j]) * B[i][j]) for j in range(3)] for i in range(3)]
assert EXP == [[10, 18, 21], [18, 10, 16], [24, 16, 10]]
assert [(i, j) for i in range(3) for j in range(3) if EXP[i][j] == WMIN] == [(0, 0), (1, 1), (2, 2)]
assert min(permutations(range(3)), key=lambda s: sum(W[i][s[i]] for i in range(3))) == (0, 1, 2)

ALT = ("On the left, the complete bipartite graph with u1, u2, u3 on top and v1, v2, v3 below. Each edge carries its "
       "weight near its top end: from u1 the weights 3, 7, 12, from u2 the weights 5, 1, 9, and from u3 the weights "
       "11, 4, 6, to v1, v2, v3. The three vertical edges u1 v1, u2 v2 and u3 v3, of weights 3, 1 and 6, are thick. "
       "On the right, a three by three table of exponents: 10, 18, 21 in the first row, 18, 10, 16 in the second, and "
       "24, 16, 10 in the third. The three cells of the diagonal, each with 10, are shaded.")


@figure("d15-fing-mvv", size=(FULL, 2.0), aspect="equal", alt=ALT)
def draw(c):
    U = [(1.4 * i, 2.0) for i in range(3)]
    V = [(1.4 * j, 0.0) for j in range(3)]
    for i in range(3):
        for j in range(3):
            thick = i == j
            c.segment(U[i], V[j], color="series1" if thick else "muted",
                      width=style.CURVE * 1.6 if thick else style.CTRL)
    for i in range(3):
        for j in range(3):
            t = 0.2 if i == j else 0.27
            px = U[i][0] + t * (V[j][0] - U[i][0])
            py = U[i][1] + t * (V[j][1] - U[i][1])
            c.label((px, py), str(W[i][j]), pos="center", size="scriptsize", halo=True)
    for i in range(3):
        c.point(U[i], label=f"u_{i + 1}", pos="above", r=2.2, size="footnotesize")
        c.point(V[i], label=f"v_{i + 1}", pos="below", r=2.2, size="footnotesize")
    x0, y0, s = 4.6, 2.1, 0.75
    for i in range(3):
        for j in range(3):
            cx, cy = x0 + (j + 0.5) * s, y0 - (i + 0.5) * s
            box = [(cx - s / 2, cy - s / 2), (cx + s / 2, cy - s / 2), (cx + s / 2, cy + s / 2), (cx - s / 2, cy + s / 2)]
            if EXP[i][j] == WMIN:
                c.region(box, color="series1")
            c.polygon(box, color="muted", width=style.GRID)
            c.label((cx, cy), str(EXP[i][j]), pos="center", size="footnotesize")
