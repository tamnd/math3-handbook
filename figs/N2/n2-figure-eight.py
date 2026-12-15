"""N2, Chapter 8, fig:inv-figure-eight.

Level curves of F(x, y) = (x^2 + y^2)^2 - 2(x^2 - y^2). The level set F = 0 is the lemniscate of Bernoulli, a
figure eight that crosses itself at the origin, where grad F = (0, 0): 0 is not a regular value. The levels -0.6
(two ovals, around the minimum points (1, 0) and (-1, 0), where F = -1) and 0.6 (one closed curve) are regular, and
there the level sets are smooth curves.

The method: the program checks that grad F vanishes at (0, 0) and (+-1, 0) and nowhere else on a grid away from
them, that F(+-1, 0) = -1, and that the drawn level curves satisfy F = c to 2e-3.
"""

import numpy as np

from mhb.figlib import figure

F = lambda x, y: (x * x + y * y) ** 2 - 2 * (x * x - y * y)
G = lambda x, y: np.array([4 * x * (x * x + y * y) - 4 * x, 4 * y * (x * x + y * y) + 4 * y])
for p in ((0, 0), (1, 0), (-1, 0)):
    assert np.allclose(G(*p), 0)
assert F(1, 0) == F(-1, 0) == -1
for x in np.linspace(-1.7, 1.7, 35):
    for y in np.linspace(-1.1, 1.1, 23):
        if min(np.hypot(x - c, y) for c in (-1, 0, 1)) > 0.1:
            assert np.linalg.norm(G(x, y)) > 1e-3


def lemniscate(n=721):
    """The lemniscate F = 0: (sqrt(2) cos t, sqrt(2) sin t cos t) / (1 + sin^2 t)."""
    ts = np.linspace(0, 2 * np.pi, n)
    return [(np.sqrt(2) * np.cos(t) / (1 + np.sin(t) ** 2), np.sqrt(2) * np.sin(t) * np.cos(t) / (1 + np.sin(t) ** 2))
            for t in ts]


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


CURVES = {0.0: [lemniscate()]}
for c in (-0.6, 0.6):
    CURVES[c] = contour(F, -1.8, 1.8, -0.9, 0.9, c, n=241)
for c, bs in CURVES.items():
    assert bs
    for b in bs:
        assert all(abs(F(x, y) - c) < 2e-3 for x, y in b)

ALT = ("A figure eight lying on its side, crossing itself at the origin. Inside each loop is a smaller oval, and "
       "outside the eight is one larger closed curve that goes around both loops, pinched in the middle.")


@figure("n2-figure-eight", size=(3.8, 2.0), alt=ALT)
def figure_eight(a):
    a.view(-1.8, 1.8, -0.85, 0.85)
    a.axes(-1.8, 1.8, -0.85, 0.85, xticks=(-1, 1), yticks=(), zero="")
    for c, col, w in ((-0.6, "muted", 0.7), (0.6, "muted", 0.7), (0.0, "accent", 1.2)):
        for b in CURVES[c]:
            a.path(b, color=col, width=w)
    a.point((0, 0))
    a.label((0.95, 0.0), "F = -0.6", pos="above", size="footnotesize")
    a.label((1.45, 0.55), "F = 0.6", pos="right", size="footnotesize")
    a.label((-1.25, 0.45), "F = 0", pos="above left", size="footnotesize", color="accent")
