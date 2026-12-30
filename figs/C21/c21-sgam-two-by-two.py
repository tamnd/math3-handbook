"""C21, Chapter 1, fig:sgam-two-by-two. Best responses in the square of 2 x 2 games.

The row player plays row 1 with probability p, and the column player plays column 1 with probability q. With
e_1 = a_11 - a_21, f_1 = a_12 - a_22, e_2 = b_11 - b_12 and f_2 = b_21 - b_22, the row player takes p = 1 when
e_1 q + f_1 (1 - q) > 0, and the column player takes q = 1 when e_2 p + f_2 (1 - p) > 0. The program builds the two
graphs from the matrices, finds the points where they meet on a fine grid of p and q, and checks them against the
text: (0, 0), (2/3, 1/3) and (1, 1) for the battle of the sexes, and (1/2, 1/2) for matching pennies.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

GAMES = [
    ("battle of the sexes", [[2, 0], [0, 1]], [[1, 0], [0, 2]]),
    ("matching pennies", [[1, -1], [-1, 1]], [[-1, 1], [1, -1]]),
]


def coeffs(A, B):
    return A[0][0] - A[1][0], A[0][1] - A[1][1], B[0][0] - B[0][1], B[1][0] - B[1][1]


def graphs(A, B):
    """The best-response graphs as polylines in the (p, q) square."""
    e1, f1, e2, f2 = coeffs(A, B)
    qs = F(f1, f1 - e1)                       # the row player is indifferent at q = qs
    ps = F(f2, f2 - e2)                       # the column player is indifferent at p = ps
    lo_q = 1 if f1 > 0 else 0                 # the best p for q < qs
    lo_p = 1 if f2 > 0 else 0                 # the best q for p < ps
    row = [(lo_q, 0), (lo_q, qs), (1 - lo_q, qs), (1 - lo_q, 1)]
    col = [(0, lo_p), (ps, lo_p), (ps, 1 - lo_p), (1, 1 - lo_p)]
    return row, col, (ps, qs)


def best_p(A, B, q):
    e1, f1, _, _ = coeffs(A, B)
    d = e1 * q + f1 * (1 - q)
    return {1} if d > 0 else {0} if d < 0 else "all"


def best_q(A, B, p):
    _, _, e2, f2 = coeffs(A, B)
    d = e2 * p + f2 * (1 - p)
    return {1} if d > 0 else {0} if d < 0 else "all"


def equilibria(A, B, n=60):
    grid = [F(k, n) for k in range(n + 1)]
    out = []
    for p in grid:
        for q in grid:
            bp, bq = best_p(A, B, q), best_q(A, B, p)
            if (bp == "all" or p in bp) and (bq == "all" or q in bq):
                out.append((p, q))
    return out


EQ = [equilibria(A, B) for _, A, B in GAMES]
assert EQ[0] == [(0, 0), (F(2, 3), F(1, 3)), (1, 1)]
assert EQ[1] == [(F(1, 2), F(1, 2))]

ALT = ("Two unit squares with p across and q up. In each square the best responses of the row player are an ink "
       "staircase with one horizontal step, and those of the column player are an accent staircase with one "
       "vertical step. Left, for the battle of the sexes, the ink path runs up the left side to q = 1/3, across, "
       "and up the right side, and the accent path runs along the bottom to p = 2/3, up, and along the top; they "
       "meet at three marked points: the two corners (0, 0) and (1, 1) and the point (2/3, 1/3). Right, for "
       "matching pennies, the two paths meet only at the center (1/2, 1/2).")


@figure("c21-sgam-two-by-two", size=(FULL, 2.35), panels=2, alt=ALT)
def two_by_two(*panels):
    for p, (name, A, B), eq in zip(panels, GAMES, EQ):
        row, col, (ps, qs) = graphs(A, B)
        p.view(-0.25, 1.2, -0.2, 1.2)
        p.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.4)
        p.polyline([(float(a), float(b)) for a, b in row], color="ink", width=1.3)
        p.polyline([(float(a), float(b)) for a, b in col], color="accent", width=1.0, dash="dashed")
        for a, b in eq:
            p.point((float(a), float(b)), r=1.9)
        p.label((0, 0), "0", pos="below left", gap=2)
        p.label((1, 0), "1", pos="below", gap=2)
        p.label((0, 1), "1", pos="left", gap=2)
        p.label((0.5, 0), "p", pos="below", gap=3)
        p.label((0, 0.5), "q", pos="left", gap=3)
        p.caption = name
