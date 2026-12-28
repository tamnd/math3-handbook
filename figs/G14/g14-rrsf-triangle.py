"""G14, Chapter 7, fig:rrsf-triangle. Three lines in a plane section of a cubic surface, and a second plane section."""

import numpy as np

from mhb.figlib import FULL, figure

A, B, C = np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([1.4, 2.6])       # the corners of the triangle
LINES = {"L": (A, B), "L'": (A, C), "L''": (B, C)}
CUT = (np.array([0.2, 1.55]), np.array([1.0, -0.25]))                             # a point and a direction


def meet(p, u, q, v):
    s, _ = np.linalg.solve(np.array([u, -v]).T, q - p)
    return p + s * u


TABLE = {("L", "L"): -1, ("L", "L'"): 1, ("L", "L''"): 1, ("L'", "L'"): -1, ("L'", "L''"): 1, ("L''", "L''"): -1}
NAMES = list(LINES)


def number(a, b):
    return TABLE.get((a, b), TABLE.get((b, a)))


assert all(sum(number(a, b) for b in NAMES) == 1 for a in NAMES)                 # H.L = 1 for each line
assert sum(number(a, b) for a in NAMES for b in NAMES) == 3                      # H^2 = 3
POINTS = [meet(*CUT, p, q - p) for p, q in LINES.values()]
assert min(np.linalg.norm(x - y) for x in POINTS for y in (A, B, C)) > 0.4       # H misses the corners

ALT = ("Left: three lines L, L' and L'' that form a triangle, and a dashed line, where the plane of H cuts "
       "the plane of the triangle. It meets each of the three lines in one point. "
       "Right: a table of the intersection numbers. Each line has minus 1 with itself and 1 with the two others, so each "
       "row has the sum 1, which is the number with H.")


@figure("g14-rrsf-triangle", size=(FULL, 2.3), alt=ALT)
def triangle(c):
    for (p, q), col in zip(LINES.values(), ("series1", "ink", "ink")):
        u = (q - p) / np.linalg.norm(q - p)
        end = 2.6 if col == "series1" else 0.6
        c.segment(p - 0.6 * u, q + end * u, color=col, width=1.4)
    p, u = CUT
    c.segment(p - 0.9 * u, p + 7.0 * u, color="series2", width=1.3, dash="dashed")
    for x in POINTS:
        c.point(x, color="series2", r=2.4)
    for x in (A, B, C):
        c.point(x, color="ink", r=2.0)
    c.label((-0.65, 0), "L", pos="left", size="small", color="series1")
    c.label((1.75, 3.05), "L'", pos="above", size="small")
    c.label((0.95, 3.1), "L''", pos="above", size="small")
    c.label((-0.75, 1.8), "H", pos="left", size="small", color="series2")
    x0, y0, dx, dy = 8.7, 2.6, 1.0, 0.72
    for j, b in enumerate([*NAMES, "H"]):
        c.label((x0 + j * dx, y0 + 0.1), b, pos="center", size="small", color="series2" if b == "H" else "ink")
    for i, a in enumerate(NAMES):
        y = y0 - (i + 1) * dy
        col = "series1" if a == "L" else "ink"
        c.label((x0 - 0.95, y), a, pos="center", size="small", color=col)
        for j, b in enumerate(NAMES):
            c.label((x0 + j * dx, y), str(number(a, b)), pos="center", size="small", color=col)
        c.label((x0 + 3 * dx, y), str(sum(number(a, b) for b in NAMES)), pos="center", size="small", color="series2")
    c.segment((x0 - 1.35, y0 - 0.27), (x0 + 3.5, y0 - 0.27), color="muted", width=0.7)
    c.segment((x0 + 2.5, y0 + 0.4), (x0 + 2.5, y0 - 3.4 * dy), color="muted", width=0.7)
