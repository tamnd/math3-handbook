"""N2, Chapter 7, fig:ext-contour-classification.

Level curves of three quadratic forms near the origin, one for each kind of symmetric 2 by 2 matrix. (a) The
positive definite form x^2 + xy + y^2 has ellipses as level curves. (b) The indefinite form x^2 + 3xy + y^2 has
hyperbolas, and its level curve of the value 0 is a pair of lines through the origin. (c) The positive semidefinite
form (x + y)^2 has parallel lines.

The method: the program checks the determinants 3/4, -5/4 and 0 of the three matrices, checks the slopes
(-3 +- sqrt 5)/2 of the two lines of panel (b), and checks that the level curves lie on their levels. The curves of
panels (a) and (b) come from marching squares.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Q1 = lambda x, y: x * x + x * y + y * y
Q2 = lambda x, y: x * x + 3 * x * y + y * y
assert np.isclose(np.linalg.det([[1, 0.5], [0.5, 1]]), 0.75)
assert np.isclose(np.linalg.det([[1, 1.5], [1.5, 1]]), -1.25)
assert np.isclose(np.linalg.det([[1, 1], [1, 1]]), 0)
for m in ((-3 + math.sqrt(5)) / 2, (-3 - math.sqrt(5)) / 2):
    assert abs(Q2(1, m)) < 1e-12
B = 1.5
def contour(f, x0, x1, y0, y1, c, n=81):
    """The level curve f = c over the box, by marching squares, as a list of polylines."""
    xs, ys = np.linspace(x0, x1, n + 1), np.linspace(y0, y1, n + 1)
    z = np.array([[f(x, y) - c for y in ys] for x in xs])
    pos = z >= 0
    pt = {}

    def cross(e):
        if e not in pt:
            kind, i, j = e
            i2, j2 = (i + 1, j) if kind == "h" else (i, j + 1)
            s = z[i, j] / (z[i, j] - z[i2, j2])
            pt[e] = (xs[i] + s * (xs[i2] - xs[i]), ys[j] + s * (ys[j2] - ys[j]))
        return e

    links = {}
    for i in range(n):
        for j in range(n):
            corners = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            edges = [("h", i, j), ("v", i + 1, j), ("h", i, j + 1), ("v", i, j)]
            cut = [edges[k] for k in range(4) if pos[corners[k]] != pos[corners[(k + 1) % 4]]]
            if len(cut) == 2:
                pairs = [(cut[0], cut[1])]
            elif len(cut) == 4:
                mid = f((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2) >= c
                b, r, t, l = edges
                pairs = [(b, r), (t, l)] if mid == pos[i, j] else [(b, l), (t, r)]
            else:
                pairs = []
            for p, q in pairs:
                links.setdefault(cross(p), []).append(cross(q))
                links.setdefault(q, []).append(p)
    seen, lines = set(), []
    starts = [e for e in links if len(links[e]) == 1] + list(links)
    for s in starts:
        if s in seen:
            continue
        line, e = [s], s
        seen.add(s)
        while True:
            nxt = [q for q in links[e] if q not in seen]
            if not nxt:
                break
            e = nxt[0]
            seen.add(e)
            line.append(e)
        if len(links[s]) == 2 and s in links[line[-1]] and len(line) > 2:
            line.append(s)
        lines.append([pt[e] for e in line])
    return lines


C1 = {c: contour(Q1, -B, B, -B, B, c) for c in (0.1, 0.4, 0.9, 1.6)}
C2 = {c: contour(Q2, -B, B, -B, B, c) for c in (-1, -0.3, 0, 0.3, 1, 2)}
for f, cs in ((Q1, C1), (Q2, C2)):
    for c, lines in cs.items():
        for line in lines:
            for x, y in line:
                assert abs(f(x, y) - c) < 0.01

ALT = ("Three square panels of level curves around the origin, for the positive definite, the indefinite and the "
       "semidefinite case. Left: nested ellipses tilted along the line y = -x. Middle: hyperbolas in four families, "
       "separated by two crossing lines through the origin. Right: parallel straight lines in the direction of y = "
       "-x, with the middle one through the origin.")


def frame(c):
    c.view(-B, B, -B, B)
    c.axes(-B, B, -B, B, xticks=(), yticks=(), zero="")
    c.point((0, 0))


@figure("n2-contour-classification", size=(FULL, 2.1), panels=3, alt=ALT)
def contour_classification(a, b, c):
    for canvas, cs in ((a, C1), (b, C2)):
        frame(canvas)
        for lev, lines in cs.items():
            for line in lines:
                canvas.path(line, color="accent" if lev == 0 else "ink", width=0.9 if lev == 0 else 0.6)
    frame(c)
    for s in (-1.2, -0.8, -0.4, 0.4, 0.8, 1.2):
        ends = ((s - B, B), (B, s - B)) if s > 0 else ((-B, s + B), (s + B, -B))
        assert all(abs(x + y - s) < 1e-12 for x, y in ends)
        c.segment(*ends, color="ink", width=0.6)
    c.segment((-B, B), (B, -B), color="accent", width=0.9)
    a.caption = "positive definite"
    b.caption = "indefinite"
    c.caption = "semidefinite"
