"""N11, Chapter 4, fig:edq-opening. Level lines of the Laplacian and of the second derivatives of one function.

The function is u = p(x) p(y) with p(t) = (1 - t^2)^2. The program finds the level lines on a grid, joins them to
curves, and checks the four integrals of the squares: 53.499 = 20.805 + 2 * 5.944 + 20.805.
"""

from mhb.figlib import FULL, figure

N = 64
LEVELS = (0.7, 2.1, 3.5, 4.9, 6.3)


def p(t):
    return (1 - t * t) ** 2


def dp(t):
    return -4 * t * (1 - t * t)


def ddp(t):
    return 12 * t * t - 4


MAPS = [lambda x, y: ddp(x) * p(y) + p(x) * ddp(y), lambda x, y: ddp(x) * p(y),
        lambda x, y: dp(x) * dp(y), lambda x, y: p(x) * ddp(y)]


def square(f, m=200):
    ts = [-1 + (2 * i + 1) / m for i in range(m)]
    return sum(f(x, y) ** 2 for x in ts for y in ts) * 4 / m ** 2


TOTAL = [square(f) for f in MAPS]
assert all(abs(a - b) < 0.02 for a, b in zip(TOTAL, (53.499, 20.805, 5.944, 20.805)))
assert abs(TOTAL[0] - TOTAL[1] - 2 * TOTAL[2] - TOTAL[3]) < 0.02


def curves(f, c):
    """The curves f = c in the square, from linear interpolation on the sides of triangles."""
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


ALT = ("Four square maps of level lines. (a) The Laplacian has closed dashed lines around the center and solid "
       "lines near the middle of each of the four sides. (b) The derivative twice in x has dashed lines in the "
       "middle and solid lines at the left and the right side. (c) The mixed derivative has one group of closed "
       "lines in each quarter, solid in the lower left and the upper right, dashed in the others. (d) Panel (b), "
       "turned by a right angle.")


@figure("n11-edq-opening", size=(FULL * 0.95, 1.45), panels=4, aspect="equal", alt=ALT)
def draw(*panels):
    for one, f in zip(panels, MAPS):
        one.view(-1.04, 1.04, -1.04, 1.04)
        one.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="muted", width=0.7)
        for c in LEVELS:
            for line in curves(f, c):
                one.path(line, color="accent", width=0.9)
            for line in curves(f, -c):
                one.path(line, color="ink", width=0.7, dash="dashed")
