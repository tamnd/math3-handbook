"""G7, Chapter 7, fig:bzt-nine. Three cubics through eight points and their ninth common point.

The cubics x^3 - 1.3x + 0.2y = 0.1 and y^3 - 1.2y - 0.2x = -0.1 meet in nine real points, which Newton's method finds.
The program then forgets one of them. The 8 x 10 matrix of the monomials at the other eight has the rank 8, so
the cubics through the eight points form a pencil. The two cubics and their sum are drawn.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

EXPO = [(a, d - a) for d in range(4) for a in range(d, -1, -1)]
value = lambda c, x, y: sum(k * x**a * y**b for k, (a, b) in zip(c, EXPO))
F = np.array([{(3, 0): 1, (1, 0): -1.3, (0, 1): 0.2, (0, 0): -0.1}.get(e, 0.0) for e in EXPO])
G = np.array([{(0, 3): 1, (0, 1): -1.2, (1, 0): -0.2, (0, 0): 0.1}.get(e, 0.0) for e in EXPO])


def newton(p):
    p = np.array(p, float)
    for _ in range(60):
        f = np.array([value(F, *p), value(G, *p)])
        J = np.array([[3 * p[0]**2 - 1.3, 0.2], [-0.2, 3 * p[1]**2 - 1.2]])
        p = p - np.linalg.solve(J, f)
    return p


ALL = np.array([newton((a, b)) for b in (-1.1, 0, 1.1) for a in (-1.1, 0, 1.1)])
assert max(abs(value(c, *p)) for c in (F, G) for p in ALL) < 1e-12
assert min(np.hypot(*(ALL[i] - ALL[j])) for i in range(9) for j in range(i)) > 0.5
EIGHT, NINE = ALL[:8], ALL[8]
MAT = np.array([[x**a * y**b for a, b in EXPO] for x, y in EIGHT])
assert len(EXPO) == 10 and np.linalg.svd(MAT)[1][-1] > 1e-2
W = (-2.1, 2.1, -1.9, 1.9)


def pieces(c):
    """The cubic c as curves: on each line through the fifth point two more points, from a quadratic equation."""
    o = EIGHT[4]
    assert abs(value(c, *o)) < 1e-9
    th = np.linspace(-np.pi / 2, np.pi / 2, 12001)
    d = np.column_stack([np.cos(th), np.sin(th)])
    v = {k: value(c, o[0] + k * d[:, 0], o[1] + k * d[:, 1]) for k in (1, -1, 2)}
    q2 = (v[1] + v[-1]) / 2                                    # f = q1 r + q2 r^2 + q3 r^3
    odd = (v[1] - v[-1]) / 2
    q3 = (v[2] - 4 * q2 - 2 * odd) / 6
    q1 = odd - q3
    disc = q2**2 - 4 * q1 * q3
    out = []
    for e in (1, -1):
        with np.errstate(all="ignore"):
            t = -q2 + e * np.sqrt(disc)
            other = -q2 - e * np.sqrt(disc)
            r = np.where(e * q2 <= 0, t / (2 * q3), 2 * q1 / other)      # one root, in the form without cancellation
        ok = (disc >= 0) & (abs(r) < 4)
        for run in np.split(np.arange(len(th)), np.flatnonzero(np.diff(ok.astype(int))) + 1):
            if not ok[run[0]] or len(run) < 3:
                continue
            pts = o + r[run][:, None] * d[run]
            ends = [None, None]                               # the double root where the branches e = 1 and e = -1 meet
            for i, (k, out_k) in enumerate(((run[0], run[0] - 1), (run[-1], run[-1] + 1))):
                if 0 <= out_k < len(th) and disc[out_k] < 0:
                    ends[i] = o - q2[k] / (2 * q3[k]) * d[k]
            pts = np.vstack([x for x in (ends[0], pts, ends[1]) if x is not None])
            out.append(thin(pts))
    return out


def thin(pts, step=0.05):
    keep = [0]
    for i in range(1, len(pts)):
        if np.hypot(*(pts[i] - pts[keep[-1]])) > step or i == len(pts) - 1:
            keep.append(i)
    return pts[keep]


THREE = [F, G, F + G]
for m in THREE:
    assert abs(MAT @ m).max() < 1e-9 and abs(value(m, *NINE)) < 1e-9
assert np.linalg.matrix_rank(np.array(THREE), tol=1e-6) == 2

ALT = ("Three cubic curves, solid, dashed and dotted, that all pass through eight filled points. They also meet in a ninth "
       "point, drawn as a circle at the upper right.")


@figure("g7-bzt-nine", size=(FULL * 0.66, 2.9), alt=ALT)
def nine(c):
    c.view(*W)
    for m, color, dash, w in zip(THREE, ("accent", "ink", "muted"), ("solid", "dashed", "dotted"), (style.CURVE, 0.9, 1.1)):
        for pts in pieces(m):
            c.path(pts, color=color, dash=dash, width=w)
    for p in EIGHT:
        c.point(p, color="ink", r=2.0)
    c.point(NINE, color="ink", hollow=True, r=2.6)
