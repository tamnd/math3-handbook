"""T8, Chapter 9, fig:dsub-minima-graph. The successive minima of Pi_c(Q) for the forms x_0, √2x_0 - x_1, √3x_0 - x_2.

The exponents are c = (1, -1/2, -1/2). The program finds the minima as examples/T8/subspace does: an LLL reduction of
the body matrix, then a complete search in the box that the reduced basis gives. It checks the table of Example 9.3
and that the product of the minima stays between 1/6 and C_3/8 = 9.92.
"""

from fractions import Fraction
from math import exp, floor, gamma, log, pi, sqrt

from mhb.figlib import figure

M = [[1, 0, 0], [sqrt(2), -1, 0], [sqrt(3), 0, -1]]
C = [1, -0.5, -0.5]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def body(q):
    return [[a * q ** (-C[i]) for a in row] for i, row in enumerate(M)]


def norm(g, x):
    return max(abs(dot(row, x)) for row in g)


def gram(b):
    star, mu = [], [[0.0] * 3 for _ in range(3)]
    for k in range(3):
        v = list(b[k])
        for j in range(k):
            mu[k][j] = dot(b[k], star[j]) / dot(star[j], star[j])
            v = [vi - mu[k][j] * sj for vi, sj in zip(v, star[j])]
        star.append(v)
    return star, mu


def reduce(g):
    """Columns of G U, LLL-reduced with the parameter 3/4, and the columns of U."""
    b = [[g[i][j] for i in range(3)] for j in range(3)]
    u = [[int(i == j) for i in range(3)] for j in range(3)]
    k = 1
    while k < 3:
        star, _ = gram(b)
        for j in range(k - 1, -1, -1):
            r = round(dot(b[k], star[j]) / dot(star[j], star[j]))
            if r:
                b[k] = [x - r * y for x, y in zip(b[k], b[j])]
                u[k] = [x - r * y for x, y in zip(u[k], u[j])]
        star, mu = gram(b)
        if dot(star[k], star[k]) >= (0.75 - mu[k][k - 1] ** 2) * dot(star[k - 1], star[k - 1]):
            k += 1
        else:
            b[k], b[k - 1], u[k], u[k - 1] = b[k - 1], b[k], u[k - 1], u[k]
            k = max(k - 1, 1)
    return b, u


def inverse3(cols):
    """The inverse of the matrix with the given columns, by the adjugate."""
    a = [[cols[j][i] for j in range(3)] for i in range(3)]
    det = (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
           + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    adj = [[a[(j + 1) % 3][(i + 1) % 3] * a[(j + 2) % 3][(i + 2) % 3] - a[(j + 1) % 3][(i + 2) % 3] * a[(j + 2) % 3][(i + 1) % 3]
            for j in range(3)] for i in range(3)]
    return [[adj[i][j] / det for j in range(3)] for i in range(3)]


def rank(vs):
    rows = [[Fraction(c) for c in v] for v in vs]
    r = 0
    for col in range(3):
        p = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            f = rows[i][col] / rows[r][col]
            rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def minima(q):
    g = body(q)
    h, u = reduce(g)
    inv = inverse3(h)
    t = max(norm(g, u[j]) for j in range(3)) * (1 + 1e-9)
    bound = [floor(t * sum(abs(c) for c in inv[j])) for j in range(3)]
    pts = []
    for y0 in range(0, bound[0] + 1):
        for y1 in range(-bound[1], bound[1] + 1):
            for y2 in range(-bound[2], bound[2] + 1):
                y = (y0, y1, y2)
                if y0 == 0 and (y1 < 0 or (y1 == 0 and y2 <= 0)):
                    continue
                x = [sum(u[j][i] * y[j] for j in range(3)) for i in range(3)]
                if x[0] < 0 or (x[0] == 0 and (x[1] < 0 or (x[1] == 0 and x[2] < 0))):
                    x = [-v for v in x]
                n = norm(g, x)
                if n <= t:
                    pts.append((n, tuple(x)))
    pts.sort()
    lam, vec = [], []
    for n, x in pts:
        if rank(vec + [x]) > len(vec):
            lam.append(n)
            vec.append(x)
            if len(vec) == 3:
                break
    return lam, vec


def cut(x, d):
    return floor(x * 10**d + 1e-9) / 10**d


TABLE = {10: ([0.7, 0.7672, 0.9920], [(7, 10, 12), (3, 4, 5), (8, 11, 14)], 0.5328),
         100: ([0.41, 0.9618, 1.1269], [(41, 58, 71), (75, 106, 130), (22, 31, 38)], 0.4444),
         1000: ([0.5453, 0.8150, 1.142], [(41, 58, 71), (280, 396, 485), (1142, 1615, 1978)], 0.5075)}
for q, (lams, vecs, prod) in TABLE.items():
    lam, vec = minima(q)
    for i in range(3):
        assert cut(lam[i], 4) == lams[i] or abs(lam[i] - lams[i]) < 1e-9, (q, i, lam[i])
        assert vec[i] == vecs[i], (q, i, vec[i])
    assert cut(lam[0] * lam[1] * lam[2], 4) == prod

V3 = 4 * pi / 3
C3 = 4**3 * 3**1.5 / V3
assert abs(gamma(2.5) - 3 * sqrt(pi) / 4) < 1e-12 and cut(C3 / 8, 2) == 9.92
TMAX = log(10**4)
SAMPLES = 700
CURVES = [[], [], [], []]
for k in range(SAMPLES + 1):
    t = TMAX * k / SAMPLES
    lam, _ = minima(exp(t))
    p = lam[0] * lam[1] * lam[2]
    assert 1 / 6 <= p <= C3 / 8, (t, p)
    for i in range(3):
        CURVES[i].append((t, log(lam[i])))
    CURVES[3].append((t, log(p)))
LOW = min(y for y in (pt[1] for pt in CURVES[0]))
HIGH = max(y for y in (pt[1] for pt in CURVES[2]))
assert -2.0 < LOW and HIGH < 1.0, (LOW, HIGH)


def apart(i):
    """The sample of curve i, away from the ends, that lies farthest from the other two curves and from the sum."""
    best = None
    for k in range(SAMPLES // 10, SAMPLES - SAMPLES // 10):
        y = CURVES[i][k][1]
        gap = min(abs(y - CURVES[j][k][1]) for j in range(4) if j != i)
        if best is None or gap > best[0]:
            best = (gap, k)
    return best[1]


LABELS = []
for i in range(3):
    k = apart(i)
    y = CURVES[i][k][1]
    above = all(y >= CURVES[j][k][1] for j in range(4) if j != i)
    LABELS.append((CURVES[i][k], "above" if above else "below"))

ALT = ("A plot against log Q from 0 to 9.2. Three broken lines in three colours for log lambda_1, log lambda_2 and "
       "log lambda_3, made of straight pieces that rise and fall. They stay between about -1.5 and 0.5. A dashed broken "
       "line for their sum stays between two dotted horizontal lines at log(1/6) and log 9.92.")


@figure("t8-dsub-minima-graph", size=(5.3, 2.9), aspect="auto", alt=ALT)
def plot(c):
    ylo, yhi = -2.2, 2.6
    c.view(-0.9, TMAX + 1.6, ylo - 0.5, yhi + 0.3)
    c.axes(0, TMAX + 0.2, ylo, yhi, xlabel=r"\log Q", ylabel="", xticks=[2, 4, 6, 8], yticks=[-2, -1, 0, 1, 2],
           origin=(0, ylo), over=0.2)
    c.segment((0, 0), (TMAX, 0), color="muted", width=0.4)
    for y, name in ((log(1 / 6), r"\log\frac16"), (log(9.92), r"\log 9.92")):
        c.segment((0, y), (TMAX, y), color="muted", width=0.5, dash="dotted")
        c.label((TMAX, y), name, pos="right", size="footnotesize", color="muted")
    for i in range(3):
        c.path(CURVES[i], color=f"series{i + 1}", width=1.0)
    c.path(CURVES[3], color="ink", width=0.8, dash="dashed")
    for i, (at, pos) in enumerate(LABELS):
        c.label(at, rf"\log\lambda_{i + 1}", pos=pos, size="footnotesize", color=f"series{i + 1}", halo=True)
