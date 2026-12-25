"""A9, Chapter 6, fig:rtsp-matrix-positions. The function eps_i - eps_j at the place (i, j) of a 3 by 3 matrix.

The program computes [h, E_ij] for h = diag(h_1, h_2, h_3) as integer matrices and checks the factor h_i - h_j. The
shade of a place depends on the pair {i, j}, so opposite functions have the same shade.
"""

from mhb.figlib import FULL, figure, tint

H = (2, 1, -3)
for i in range(3):
    for j in range(3):
        left = [[H[a] * (a == i and b == j) for b in range(3)] for a in range(3)]
        right = [[H[b] * (a == i and b == j) for b in range(3)] for a in range(3)]
        assert left[i][j] - right[i][j] == H[i] - H[j]
SHADE = {frozenset((0, 1)): 0.55, frozenset((1, 2)): 0.72, frozenset((0, 2)): 0.88}

ALT = ("A square of three by three places. The place in row i and column j off the diagonal holds the function "
       "eps_i - eps_j. The pairs of places (i, j) and (j, i) have one shade each, in three shades. The three diagonal "
       "places hold the letter H.")


@figure("a9-rtsp-matrix-positions", size=(FULL, 2.0), alt=ALT)
def matrix_positions(c):
    w, h = 1.5, 0.75
    for i in range(3):
        for j in range(3):
            x, y = j * w, -i * h
            fill = "white" if i == j else tint("accent", SHADE[frozenset((i, j))])
            c.polygon([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], fill=fill, color="ink", width=0.6)
            text = "H" if i == j else rf"\varepsilon_{i + 1} - \varepsilon_{j + 1}"
            c.label((x + w / 2, y - h / 2), text, pos="center", size="small")
