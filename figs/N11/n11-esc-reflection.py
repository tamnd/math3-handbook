"""N11, Chapter 6, fig:esc-reflection. Level lines of a harmonic function in a half-disc, reflected, and of its derivatives.

The function is v = y (1 + x + x^2/2 - y^2/6). The program checks that it is harmonic, that v and its derivative in
x are odd in y, and that its derivative in y is even.
"""

import math

from mhb.figlib import FULL, figure

N = 80


def v(x, y):
    return y * (1 + x + x * x / 2 - y * y / 6)


MAPS = [v, lambda x, y: y * (1 + x), lambda x, y: 1 + x + x * x / 2 - y * y / 2]
LEVELS = [[0.15, 0.45, 0.75, 1.05, 1.35], [0.1, 0.3, 0.5, 0.7, 0.9, 1.1], [0.3, 0.6, 0.9, 1.2, 1.5, 1.8, 2.1, 2.4]]
X, Y, H = 0.3, 0.4, 1e-3
assert abs(v(X + H, Y) + v(X - H, Y) + v(X, Y + H) + v(X, Y - H) - 4 * v(X, Y)) / H ** 2 < 1e-6
assert abs((v(X + H, Y) - v(X - H, Y)) / (2 * H) - MAPS[1](X, Y)) < 1e-6
assert abs((v(X, Y + H) - v(X, Y - H)) / (2 * H) - MAPS[2](X, Y)) < 1e-6
assert all(MAPS[k](X, -Y) == sign * MAPS[k](X, Y) for k, sign in enumerate((-1, -1, 1)))


def curves(f, c):
    """The curves f = c in the square (-1, 1)^2, from linear interpolation on the sides of triangles."""
    v = [[f(-1 + 2 * i / N, -1 + 2 * j / N) - c for j in range(N + 1)] for i in range(N + 1)]
    at, links = {}, {}
    for i in range(N):
        for j in range(N):
            for tri in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i, j + 1))):
                cut = []
                for k in range(3):
                    a, b = sorted((tri[k], tri[(k + 1) % 3]))
                    s, t = v[a[0]][a[1]], v[b[0]][b[1]]
                    if (s > 0) != (t > 0):
                        q = s / (s - t)
                        at[a, b] = tuple(-1 + 2 * (a[m] + q * (b[m] - a[m])) / N for m in (0, 1))
                        cut.append((a, b))
                if cut:
                    links.setdefault(cut[0], []).append(cut[1])
                    links.setdefault(cut[1], []).append(cut[0])
    out = []
    while links:
        start = next((e for e in links if len(links[e]) == 1), next(iter(links)))
        line, e = [at[start]], start
        while links.get(e):
            n = links[e].pop()
            links[n].remove(e)
            if not links[e]:
                del links[e]
            line.append(at[n])
            e = n
        links.pop(e, None)
        out.append(line)
    return out


def clip(line):
    """The parts of a line in the unit disc."""
    part = []
    for p in line:
        if math.hypot(*p) <= 1:
            part.append(p)
        else:
            if len(part) > 1:
                yield part
            part = []
    if len(part) > 1:
        yield part


ALT = ("Three discs, each cut by a horizontal line through the center. (a) Solid level lines in the upper half and "
       "their mirror images, dashed, in the lower half. (b) The same for steeper lines; the horizontal line itself "
       "is a level line. (c) Solid level lines that cross the horizontal line at right angles.")


@figure("n11-esc-reflection", size=(FULL * 0.9, 1.75), panels=3, aspect="equal", alt=ALT)
def draw(*panels):
    for c, f, levels in zip(panels, MAPS, LEVELS):
        c.view(-1.05, 1.05, -1.05, 1.05)
        c.circle((0, 0), 1, color="muted", width=0.7)
        c.segment((-1, 0), (1, 0), color="ink", width=1.0)
        for level in levels:
            for line in curves(f, level):
                for part in clip(line):
                    c.path(part, color="accent", width=0.9)
            for line in curves(f, -level):
                for part in clip(line):
                    c.path(part, color="ink", width=0.7, dash="dashed")
