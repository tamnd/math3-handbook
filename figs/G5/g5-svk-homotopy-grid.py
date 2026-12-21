"""G5, Chapter 3, fig:svk-homotopy-grid. The square of a homotopy cut into bricks.

The square I x I is cut by m = 6 columns and n = 5 rows into rectangles. In the rows 2 and 4 every inner vertical edge
is moved right by 0.22 of a column, less than a quarter, so the rows lie like bricks. The rectangles R_1, ..., R_30
are numbered row by row from the bottom, left to right. The first nine are shaded. The path gamma_9 runs from the left
edge to the right edge along the top of R_7, R_8, R_9, down the right side of R_9 and along the top of R_4, R_5, R_6;
it separates R_1, ..., R_9 from the rest. The path gamma_10 runs the same way but goes over R_10 too. The program
checks that each corner of the grid lies in at most three rectangles, that gamma_9 and gamma_10 differ only on the
boundary of R_10, and that the rectangles of each row fill the square without overlap. The axis labels s and t sit
at the middles of the bottom and left edges, with 0 and 1 at the corners.
"""

import numpy as np

from mhb.figlib import FULL, figure

M, N, SHIFT = 6, 5, 0.22
W, H = 3.0, 2.0     # the drawn square is W by H; the text calls it I x I


def xs(row):
    """The x coordinates of the vertical edges of the row (0 is the bottom row)."""
    d = SHIFT if row % 2 == 1 else 0.0
    return [0.0] + [(i + d) * W / M for i in range(1, M)] + [W]


def ys():
    return [j * H / N for j in range(N + 1)]


RECTS = []   # (x0, y0, x1, y1), numbered from the bottom row, left to right
for row in range(N):
    x = xs(row)
    y0, y1 = ys()[row], ys()[row + 1]
    for i in range(M):
        RECTS.append((x[i], y0, x[i + 1], y1))
assert len(RECTS) == M * N
for row in range(N):
    assert abs(sum(r[2] - r[0] for r in RECTS[row * M:(row + 1) * M]) - W) < 1e-12

corners = {(round(x, 9), round(r[k], 9)) for r in RECTS for x in (r[0], r[2]) for k in (1, 3)}
for p in corners:
    near = [r for r in RECTS if r[0] - 1e-9 <= p[0] <= r[2] + 1e-9 and r[1] - 1e-9 <= p[1] <= r[3] + 1e-9]
    assert len(near) <= 3, (p, len(near))


def gamma(r):
    """The path that separates R_1, ..., R_r from the rest: along the top of the last full row, then up a step."""
    row, k = divmod(r, M)          # row full rows, then k rectangles of the next row
    y = ys()
    if k == 0:
        return [(0, y[row]), (W, y[row])]
    x = xs(row)[k]
    return [(0, y[row + 1]), (x, y[row + 1]), (x, y[row]), (W, y[row])]


g9, g10 = gamma(9), gamma(10)
R10 = RECTS[9]
assert g9[0] == g10[0] and g9[-1] == g10[-1]
assert abs(g9[1][0] - R10[0]) < 1e-12 and abs(g10[1][0] - R10[2]) < 1e-12

ALT = ("A rectangle cut into a grid of six columns and five rows, where the second and fourth rows are shifted a "
       "little to the right like bricks in a wall. The bottom row and the first three cells of the second row are "
       "shaded. A thick path runs from the left side along the top of those three cells, steps down, and runs along "
       "the top of the bottom row to the right side. The next cell is marked R ten, and a dashed path goes over it.")


@figure("g5-svk-homotopy-grid", size=(FULL * 0.7, 1.9), alt=ALT)
def plot(c):
    for k, (x0, y0, x1, y1) in enumerate(RECTS):
        if k < 9:
            c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent")
    for row in range(N):
        y0, y1 = ys()[row], ys()[row + 1]
        for x in xs(row)[1:-1]:
            c.segment((x, y0), (x, y1), color="muted", width=0.5)
    for y in ys()[1:-1]:
        c.segment((0, y), (W, y), color="muted", width=0.5)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=0.8)
    c.path(g9, color="accent", width=1.8)
    c.path(np.array(g10) + (0, 0.035), color="ink", width=0.9, dash="dashed")
    x0, y0, x1, y1 = R10
    c.label(((x0 + x1) / 2, (y0 + y1) / 2 - 0.02), "R_{10}", pos="center", size="footnotesize")
    c.label(((RECTS[1][0] + RECTS[1][2]) / 2, (RECTS[1][1] + RECTS[1][3]) / 2), "R_2", pos="center",
            size="footnotesize")
    c.label(g9[0], r"\gamma_9", pos="left", size="footnotesize", color="accent")
    c.label(g10[2], r"\gamma_{10}", pos="above right", size="footnotesize", halo=True)
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.label((W, 0), "1", pos="below", size="footnotesize")
    c.label((0, H), "1", pos="left", size="footnotesize")
    c.label((W / 2, 0), "s", pos="below", size="footnotesize")
    c.label((0, 0.75 * H), "t", pos="left", size="footnotesize")
