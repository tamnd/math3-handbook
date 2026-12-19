"""N2, Chapter 7, fig:ext-gradient-descent-path.

Two runs of gradient descent (alg:gradient-descent), drawn over level curves. (a) The valley
f(x, y) = (x^2 + 10y^2)/2 with the fixed step t = 2/11 from (4, 1): the path zigzags across the valley, and each step
multiplies the distance to the minimum by 9/11. (b) Rosenbrock's function 100(y - x^2)^2 + (1 - x)^2 with
backtracking from (-1.2, 1): the path drops into the curved valley near the parabola y = x^2 (dashed) and then
creeps along it to the minimum (1, 1), in about 6400 steps.

The method: the program runs the two methods as in the Go package examples/N2/graddescent, with the same constants
(t0 = 1/100 in panel (b), c = 1e-4, tolerance 1e-4 for the gradient), checks the factor 9/11 in panel (a), checks that f decreases at
each step, and checks that the run of panel (b) ends near (1, 1) after between 5500 and 7500 steps.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

valley = lambda x, y: (x * x + 10 * y * y) / 2
rosen = lambda x, y: 100 * (y - x * x) ** 2 + (1 - x) ** 2


def rosen_grad(x, y):
    return (-400 * x * (y - x * x) - 2 * (1 - x), 200 * (y - x * x))


def fixed(x, y, t, n):
    path = [(x, y)]
    for _ in range(n):
        x, y = x - t * x, y - t * 10 * y
        path.append((x, y))
    return path


def backtracking(f, grad, x, y, t0=1.0, c=1e-4, tol=1e-4, max_iter=100000):
    path = [(x, y)]
    for _ in range(max_iter):
        gx, gy = grad(x, y)
        gg = gx * gx + gy * gy
        if math.sqrt(gg) <= tol:
            break
        fx, t = f(x, y), t0
        while f(x - t * gx, y - t * gy) > fx - c * t * gg:
            t /= 2
        x, y = x - t * gx, y - t * gy
        path.append((x, y))
    return path


A = fixed(4.0, 1.0, 2 / 11, 14)
for k, (x, y) in enumerate(A):
    assert abs(math.hypot(x, y) - (9 / 11) ** k * math.hypot(4, 1)) < 1e-12
B = backtracking(rosen, rosen_grad, -1.2, 1.0, t0=0.01)
assert 5500 <= len(B) - 1 <= 7500 and math.hypot(B[-1][0] - 1, B[-1][1] - 1) < 1e-3
assert all(rosen(*q) < rosen(*p) for p, q in zip(B, B[1:]))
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


CA = [line for c in (0.5, 2, 4.5, 8.5) for line in contour(valley, -0.6, 4.6, -1.3, 1.3, c, n=121)]
CB = [line for c in (0.5, 3, 12, 50, 150) for line in contour(rosen, -1.6, 1.6, -0.6, 1.9, c, n=161)]
assert CA and CB

ALT = ("Left: long thin ellipses around the origin as level curves, and a zigzag path from the point (4, 1) to "
       "the origin, crossing the long axis at each step. Right: curved level curves of Rosenbrock's function around "
       "a dashed parabola, and a path from (-1.2, 1) that falls to the parabola and follows it in many small steps "
       "to the point (1, 1).")


@figure("n2-gradient-descent-path", size=(FULL, 2.4), panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def gradient_descent_path(a, b):
    a.view(-0.6, 4.6, -1.3, 1.3)
    a.axes(-0.6, 4.6, -1.3, 1.3, xticks=(4,), yticks=(-1, 1), zero="", xticklabels=("",), yticklabels=("", ""))
    for p, t, pos in (((4, 0), "4", "below"), ((0, -1), "-1", "left"), ((0, 1), "1", "left")):
        a.label(p, t, pos=pos, size="footnotesize", gap=2.6, halo=True)
    for line in CA:
        a.path(line, color="muted", width=0.5)
    a.polyline(A, color="accent", width=0.9)
    a.points(A[:6], r=1.2)
    a.point((4, 1), r"\mathbf{x}_0", pos="above")
    a.caption = "a fixed step on a valley"
    b.view(-1.6, 1.6, -0.6, 1.9)
    b.axes(-1.6, 1.6, -0.6, 1.9, xticks=(-1, 1), yticks=(1,), zero="", xticklabels=("", ""), yticklabels=("",))
    for p, t, pos in (((-1, 0), "-1", "below"), ((1, 0), "1", "below"), ((0, 1), "1", "left")):
        b.label(p, t, pos=pos, size="footnotesize", gap=2.6, halo=True)
    for line in CB:
        b.path(line, color="muted", width=0.5)
    b.function(lambda x: x * x, -1.35, 1.35, color="ink", width=0.5, dash="dashed")
    b.polyline(B, color="accent", width=0.9)
    b.point((-1.2, 1), r"\mathbf{x}_0", pos="above left")
    b.point((1, 1), pos="right")
    b.caption = "backtracking on Rosenbrock's function"
