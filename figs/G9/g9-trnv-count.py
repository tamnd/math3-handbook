"""G9, Chapter 2, fig:trnv-count. The crossings of two closed curves and the boxes of the certificate.

P(s) = (1.1 cos a + 0.35 cos 2a, sin a - 0.4 sin 2a) with a = 2 pi s, and Q(t) = (0.1 + cos b, 0.06 + 0.95 sin b) with
b = 2 pi t. (a) The curves and their crossings. (b) The zero sets of the two components of F(s, t) = P(s) - Q(t) and
the boxes B' of alg:trnv-crossings. The program repeats the algorithm of examples/G9/transversality with intervals of
ordinary numbers, without rounding of the ends, and checks that each box holds one crossing found by Newton's method.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi
# The coefficients of cos and sin for k = 0, 1, 2 of the two components.
P = [((0, 1.1, 0.35), (0, 0, 0)), ((0, 0, 0), (0, 1.0, -0.4))]
Q = [((0.1, 1.0, 0), (0, 0, 0)), ((0.06, 0, 0), (0, 0.95, 0))]


def value(c, t):
    return sum(c[0][k] * np.cos(TAU * k * t) + c[1][k] * np.sin(TAU * k * t) for k in range(3))


def slope(c, t):
    return sum(TAU * k * (c[1][k] * np.cos(TAU * k * t) - c[0][k] * np.sin(TAU * k * t)) for k in range(3))


def cos_range(lo, hi):
    """The range of cos(2 pi x) for x in [lo, hi]."""
    ends = [math.cos(TAU * lo), math.cos(TAU * hi)]
    top = 1.0 if math.floor(hi) >= math.ceil(lo) else max(ends)
    low = -1.0 if math.floor(hi - 0.5) >= math.ceil(lo - 0.5) else min(ends)
    return low, top


def scaled(a, r):
    return (a * r[0], a * r[1]) if a >= 0 else (a * r[1], a * r[0])


def enclose(c, box, diff=False):
    lo = hi = 0.0
    for k in range(3):
        cs = cos_range(k * box[0], k * box[1])
        sn = cos_range(k * box[0] - 0.25, k * box[1] - 0.25)
        w = TAU * k
        parts = (scaled(w * c[1][k], cs), scaled(-w * c[0][k], sn)) if diff else (scaled(c[0][k], cs), scaled(c[1][k], sn))
        lo, hi = lo + parts[0][0] + parts[1][0], hi + parts[0][1] + parts[1][1]
    return lo, hi


def slopes(b):
    out = []
    for i in range(2):
        d, e = enclose(P[i], b[0], True), enclose(Q[i], b[1], True)
        out.append((d, (-e[1], -e[0])))
    return out


def certify(b):
    """The box K of the certificate for the box b, or None."""
    c = [(b[0][0] + b[0][1]) / 2, (b[1][0] + b[1][1]) / 2]
    d = slopes(b)
    mid = np.array([[(x[0] + x[1]) / 2 for x in row] for row in d])
    if abs(np.linalg.det(mid)) < 1e-9:
        return None
    y = np.linalg.inv(mid)
    f = [value(P[i], c[0]) - value(Q[i], c[1]) for i in range(2)]
    k = []
    for i in range(2):
        lo = hi = c[i] - y[i] @ f
        for j in range(2):
            r = 0.0
            for end in (0, 1):
                rows = [scaled(-y[i][m], d[m][j]) for m in range(2)]
                r = max(r, abs((i == j) + rows[0][end] + rows[1][end]))
            half = (b[j][1] - b[j][0]) / 2
            lo, hi = lo - r * half, hi + r * half
        k.append((lo, hi))
    return k


def search(n=16):
    todo = [((i / n, (i + 1) / n), (j / n, (j + 1) / n)) for i in range(n) for j in range(n)]
    found = []
    while todo:
        b = todo.pop()
        away = False
        for i in range(2):
            p, q = enclose(P[i], b[0]), enclose(Q[i], b[1])
            away = away or p[1] < q[0] or q[1] < p[0]
        if away:
            continue
        big = [(x[0] - (x[1] - x[0]) / 4, x[1] + (x[1] - x[0]) / 4) for x in b]
        k = certify(big)
        if k:
            if any(k[i][1] < big[i][0] or big[i][1] < k[i][0] for i in range(2)):
                continue
            if all(big[i][0] < k[i][0] and k[i][1] < big[i][1] for i in range(2)):
                centre = np.array([(x[0] + x[1]) / 2 for x in k])
                if all(np.abs((centre - z + 0.5) % 1 - 0.5).max() > 1e-2 for z, _ in found):
                    found.append((centre, big))
                continue
        assert b[0][1] - b[0][0] > 1e-5
        m = [(x[0] + x[1]) / 2 for x in b]
        todo += [(s, t) for s in ((b[0][0], m[0]), (m[0], b[0][1])) for t in ((b[1][0], m[1]), (m[1], b[1][1]))]
    return found


FOUND = search()
ZEROS = []
for z, big in FOUND:
    for _ in range(30):
        f = np.array([value(P[i], z[0]) - value(Q[i], z[1]) for i in range(2)])
        z = z - np.linalg.solve([[slope(P[i], z[0]), -slope(Q[i], z[1])] for i in range(2)], f)
    assert all(big[i][0] < z[i] < big[i][1] for i in range(2)) and np.abs(f).max() < 1e-12
    ZEROS.append(z)
assert len(ZEROS) == 6

S = np.linspace(0, 1, 121)


def zero_lines(i):
    """The zero set of F_i as polylines: one point on each edge of the grid where F_i changes its sign, and one
    segment for each pair of such edges of a cell."""
    F = value(P[i], S)[:, None] - value(Q[i], S)[None, :] + 1e-9
    near = {}
    n = len(S) - 1
    for j in range(n):
        for k in range(n):
            loop = [(j, k), (j + 1, k), (j + 1, k + 1), (j, k + 1), (j, k)]
            cut = [tuple(sorted((u, v))) for u, v in zip(loop[:-1], loop[1:]) if F[u] * F[v] < 0]
            for u, v in zip(cut[::2], cut[1::2]):
                near.setdefault(u, []).append(v)
                near.setdefault(v, []).append(u)

    def spot(edge):
        (u, v), a, b = edge, F[edge[0]], F[edge[1]]
        w = a / (a - b)
        return S[u[0]] + w * (S[v[0]] - S[u[0]]), S[u[1]] + w * (S[v[1]] - S[u[1]])

    lines, used = [], set()
    for start in sorted(near, key=lambda e: len(near[e])):       # the ends on the edge of the square come first
        if start in used:
            continue
        line = [start]
        used.add(start)
        while True:
            step = [e for e in near[line[-1]] if e not in used]
            if not step:
                break
            line.append(step[0])
            used.add(step[0])
        if line[0] in near[line[-1]] and len(line) > 2:
            line.append(line[0])
        lines.append([spot(e) for e in line])
    return lines


LINES = [zero_lines(0), zero_lines(1)]
assert all(abs(value(P[i], s) - value(Q[i], t)) < 0.02 for i in range(2) for w in LINES[i] for s, t in w)
ALT = ("Two panels. On the left, two closed curves in the plane with a dot at each of their six crossings. On the right, a "
       "square with two families of curves in two colours. A small box marks each of the six points where curves of "
       "different colours cross.")


@figure("g9-trnv-count", size=(FULL * 0.95, 2.6), panels=2, share=False, alt=ALT)
def count(a, b):
    ts = np.linspace(0, 1, 241)
    a.path(list(zip(value(P[0], ts), value(P[1], ts))), color="series1", width=1.3)
    a.path(list(zip(value(Q[0], ts), value(Q[1], ts))), color="series2", width=1.3)
    for s, _ in ZEROS:
        a.point((value(P[0], s), value(P[1], s)), color="ink", r=2.0)
    a.label((float(value(P[0], 0.0)), float(value(P[1], 0.0))), "P", pos="above right", color="series1", gap=4)
    a.label((float(value(Q[0], 0.25)), float(value(Q[1], 0.25))), "Q", pos="above", color="series2", gap=4)
    b.view(-0.12, 1.06, -0.12, 1.06)
    b.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5)
    for lines, colour in zip(LINES, ("series4", "series3")):
        for w in lines:
            b.path([tuple(p) for p in w], color=colour, width=1.1)
    for (_, big), _z in zip(FOUND, ZEROS):
        (s0, s1), (t0, t1) = big
        b.path([(s0, t0), (s1, t0), (s1, t1), (s0, t1)], color="ink", width=0.9, closed=True)
    b.label((0.5, 0), "s", pos="below", gap=4)
    b.label((0, 0.5), "t", pos="left", gap=4)
