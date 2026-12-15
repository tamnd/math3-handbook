"""D2, Chapter 2, fig:lgv-tableau-paths. A semistandard tableau of shape (3, 2, 1) with entries at most 4 and its paths.

Row i of the tableau gives the path from A_i = (1 - i, 1) to B_i = (lambda_i - i + 1, 4) whose E steps lie at the
heights of the entries of the row, in order; all other steps are N. The method: the program checks that the tableau
is semistandard, builds the three paths, checks that they end at the sinks and share no point, and reads the entries
back from the heights of the E steps.
"""

from mhb.figlib import FULL, figure, style

T = [[1, 1, 3], [2, 3], [4]]
N = 4
SHAPE = [len(r) for r in T]
assert all(r[j] <= r[j + 1] for r in T for j in range(len(r) - 1))
assert all(T[i][j] < T[i + 1][j] for i in range(len(T) - 1) for j in range(len(T[i + 1])))


def row_path(i, row):
    x, y = 1 - i, 1
    pts = [(x, y)]
    for h in row:
        while y < h:
            y += 1
            pts.append((x, y))
        x += 1
        pts.append((x, y))
    while y < N:
        y += 1
        pts.append((x, y))
    return pts


PATHS = [row_path(i + 1, r) for i, r in enumerate(T)]
for i, p in enumerate(PATHS, start=1):
    assert p[-1] == (SHAPE[i - 1] - i + 1, N)
    assert [q[1] for s, q in zip(p, p[1:]) if q[0] > s[0]] == T[i - 1]
assert all(not set(PATHS[i]) & set(PATHS[j]) for i in range(3) for j in range(i + 1, 3))

ALT = ("Left: a tableau with three rows of boxes, of lengths 3, 2 and 1, holding 1 1 3, then 2 3, then 4. Right: a "
       "grid with three coloured staircase paths, one for each row, that start at the height 1 and end at the height "
       "4. Each path takes a step to the right at the height of each entry of its row. The paths do not touch.")


@figure("d2-lgv-tableau-paths", size=(FULL, 1.75), alt=ALT)
def tableau_paths(c):
    s = 0.5
    for i, r in enumerate(T):
        for j, v in enumerate(r):
            x, y = j * s, 0.85 - i * s
            c.polygon([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], color="ink", width=style.VECTOR)
            c.label((x + s / 2, y - s / 2), str(v), pos="center", color=f"series{i + 1}")
    ox, oy = 4.2 * s + 2 * s, -2.3 * s
    def at(p):
        return (ox + s * p[0], oy + s * p[1])
    c.grid(ox + s * -2.5, ox + s * 3.5, oy + s * 0.5, oy + s * 4.5, step=s, color="light")
    for h in range(1, N + 1):
        c.label(at((-2.5, h)), str(h), pos="left", size="footnotesize", color="muted")
    for i, p in enumerate(PATHS, start=1):
        col = f"series{i}"
        c.polyline([at(q) for q in p], color=col, width=style.CURVE)
        c.point(at(p[0]), rf"A_{i}", pos="below", color=col, r=2.0)
        c.point(at(p[-1]), rf"B_{i}", pos="above", color=col, r=2.0)
