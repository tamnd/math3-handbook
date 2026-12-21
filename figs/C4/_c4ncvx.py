"""C4, Chapter 12, helpers of the figure programs c4-ncvx-*: Python copies of the programs of examples/C4/nonconvex
(gradient descent on the saddle example f(x, y) = x^2/2 - y^2/2 + y^4/4 with the step 1/8, Piyavskii's algorithm, and
the linear relaxations of branch and bound), so that the figures use the numbers of the Go tests. Random starts use
the generator SplitMix64 of _c4prox."""

import math
from fractions import Fraction
from itertools import combinations

import numpy as np

STEP = 1 / 8


def saddle(x, y):
    return x * x / 2 - y * y / 2 + y ** 4 / 4


def saddle_grad(x, y):
    return x, y ** 3 - y


def run(x, y, step=STEP, eps=1e-10, limit=100000):
    """As Run in Go: the path of gradient descent, and the number of iterates within 1/2 of the saddle."""
    path, near = [(x, y)], 0
    for _ in range(limit):
        if math.hypot(x, y) < 0.5:
            near += 1
        gx, gy = saddle_grad(x, y)
        if math.hypot(gx, gy) <= eps:
            break
        x, y = x - step * gx, y - step * gy
        path.append((x, y))
    return path, near


def saddle_level(c, n=200):
    """The closed curves of the level set f = c, as lists of points: x = +-sqrt(2c + y^2 - y^4/2) on each interval of
    y where the radicand is >= 0."""
    s = math.sqrt(1 + 4 * c)
    if c < 0:
        spans = [(math.sqrt(1 - s), math.sqrt(1 + s)), (-math.sqrt(1 + s), -math.sqrt(1 - s))]
    else:
        spans = [(-math.sqrt(1 + s), math.sqrt(1 + s))]
    out = []
    for a, b in spans:
        t = (1 - np.cos(np.linspace(0, math.pi, n))) / 2
        ys = a + (b - a) * t
        xs = np.sqrt(np.maximum(2 * c + ys ** 2 - ys ** 4 / 2, 0))
        out.append(list(zip(xs, ys)) + list(zip(-xs[::-1], ys[::-1])))
    return out


def piyavskii(f, a, b, L, eps, limit):
    """As Piyavskii in Go: the evaluated points in order, the best value and the least value of the sawtooth."""
    nodes = [(a, f(a)), (b, f(b))]
    pts = [a, b]
    while len(pts) < limit:
        best = min(q[1] for q in nodes)
        lows = [((nodes[i][1] + nodes[i + 1][1]) / 2 - L * (nodes[i + 1][0] - nodes[i][0]) / 2, i)
                for i in range(len(nodes) - 1)]
        low, s = min(lows)
        if best - low <= eps:
            return pts, best, low
        x = (nodes[s][0] + nodes[s + 1][0]) / 2 + (nodes[s][1] - nodes[s + 1][1]) / (2 * L)
        nodes = sorted(nodes + [(x, f(x))])
        pts.append(x)
    return pts, min(q[1] for q in nodes), None


def lp2(c, rows):
    """max <c, x> over the polygon of the rows (a1, a2, b), meaning a1 x1 + a2 x2 <= b, in exact arithmetic by the
    vertices: the best vertex, or None when the polygon is empty. The polygons of the figure are bounded."""
    best = None
    for (p, q) in combinations(rows, 2):
        det = p[0] * q[1] - p[1] * q[0]
        if det == 0:
            continue
        x1 = Fraction(p[2] * q[1] - p[1] * q[2], det)
        x2 = Fraction(p[0] * q[2] - p[2] * q[0], det)
        if all(r[0] * x1 + r[1] * x2 <= r[2] for r in rows):
            v = c[0] * x1 + c[1] * x2
            if best is None or v > best[0]:
                best = (v, (x1, x2))
    return best
