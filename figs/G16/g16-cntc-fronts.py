"""G16, Chapter 8, fig:cntc-fronts. Four fronts: two unknots, a right trefoil and a left trefoil.

A strand is a list of points where it is horizontal. Near a cusp the height differs from that of the cusp by a multiple
of |q - q_0|^(3/2). The program finds the crossings, cuts the strand with the larger slope there, and asserts the
numbers of cusps and crossings, the writhe, and tb = writhe - (number of cusps)/2.
"""

import math

import numpy as np

from mhb.figlib import figure

M = 60


def strand(*pts):
    """The graph through the points (q, z, kind) with the kind c (cusp) or f (flat)."""
    out = []
    for (q0, z0, k0), (q1, z1, k1) in zip(pts, pts[1:]):
        s = np.linspace(0, 1, M + 1)
        x, y = s ** (1.5 if k0 == "c" else 2), (1 - s) ** (1.5 if k1 == "c" else 2)
        out.append(np.stack([q0 + s * (q1 - q0), z0 + (z1 - z0) * x / (x + y)], axis=-1)[0 if not out else 1:])
    return np.concatenate(out)


def knot(strands):
    """Order the strands to one closed curve. The result is the list of (index, direction)."""
    walk, at = [(0, 1)], strands[0][-1]
    while len(walk) < len(strands):
        for i, s in enumerate(strands):
            if i not in [j for j, _ in walk] and (np.allclose(s[0], at) or np.allclose(s[-1], at)):
                d = 1 if np.allclose(s[0], at) else -1
                walk.append((i, d))
                at = s[-1] if d == 1 else s[0]
                break
        else:
            raise AssertionError("more than one component")
    assert np.allclose(at, strands[0][0])
    assert all(a[1] == -b[1] for a, b in zip(walk, walk[1:] + walk[:1]))   # each end is a cusp
    return walk


def crossings(strands):
    """The points where two strands cross inside, with the strand in front (smaller slope) first."""
    out = []
    for i in range(len(strands)):
        for j in range(i):
            s, t = strands[i], strands[j]
            lo, hi = max(s[0, 0], t[0, 0]), min(s[-1, 0], t[-1, 0])
            q = np.linspace(lo, hi, 4001)[2:-2] + 1e-4   # no sample at a crossing
            if len(q) < 10 or q[-1] <= q[0]:
                continue
            f = np.interp(q, s[:, 0], s[:, 1]) - np.interp(q, t[:, 0], t[:, 1])
            for k in np.nonzero(f[:-1] * f[1:] <= 0)[0]:
                front, back = (i, j) if f[k + 1] < f[k] else (j, i)
                out.append((front, back, q[k]))
    return out


t = np.linspace(0, 2 * math.pi, 241)
q, p, z = np.cos(t), np.sin(2 * t), -2 / 3 * np.sin(t) ** 3
assert np.allclose(np.sin(2 * t) * -np.sin(t), -2 * np.sin(t) ** 2 * np.cos(t))   # z' = p q'
A = [3 + 3 * np.stack([q, z], axis=-1)[k] for k in (slice(120, None, -1), slice(120, 241))]
B = [strand((0, 1.4, "c"), (2.2, 3.0, "f"), (4.3, 2.5, "c")), strand((2.3, 1.5, "c"), (4.3, 2.5, "c")),
     strand((2.3, 1.5, "c"), (6.4, 0.9, "c")), strand((0, 1.4, "c"), (3.2, 0, "f"), (6.4, 0.9, "c"))]
L, F = (lambda q, z: (q, z, "c")), (lambda q, z: (q, z, "f"))
C = [strand(L(0, 0.5), F(3, -0.2), L(6, 0.5)), strand(L(0, 2.5), F(3, 3.2), L(6, 2.5)),
     strand(L(0, 0.5), F(1.2, 1), F(2.4, 2), F(3.6, 1), F(4.8, 2), L(6, 2.5)),
     strand(L(0, 2.5), F(1.2, 2), F(2.4, 1), F(3.6, 2), F(4.8, 1), L(6, 0.5))]
D = [strand(L(0, 0.5), F(1.9, 0), F(3.3, 0), F(4.4, 1), F(5.5, 0), L(7.6, 1.5)),
     strand(L(0, 2.5), F(3, 3.1), L(7.6, 1.5)),
     strand(L(0, 0.5), F(1.1, 1), F(2.2, 2), F(3.3, 1), F(4.4, 0), F(5.5, 1), L(6.5, 1.5)),
     strand(L(0, 2.5), F(1.1, 2), F(2.2, 1), F(3.3, 2), F(5.0, 2), L(6.5, 1.5))]
FRONTS = ((A, 2, 0, 0, -1), (B, 4, 0, 0, -2), (C, 4, 3, 3, 1), (D, 4, 4, -4, -6))
for S, cusps, number, writhe, tb in FRONTS:
    way, X = dict(knot(S)), crossings(S)
    assert (len(S), len(X)) == (cusps, number)
    assert sum(way[i] * way[j] for i, j, _ in X) == writhe
    assert writhe - cusps // 2 == tb

ALT = ("Four curves with pointed cusps on the left and on the right and no vertical tangents. The first is a lens "
       "with two cusps. The second is a lens whose upper side has a zigzag. The third has two cusps on each side and "
       "three crossings in a row in the middle. The fourth has two cusps on the left, four crossings, and one cusp "
       "inside another one on the right.")


@figure("g16-cntc-fronts", size=(5.0, 3.2), panels=4, cols=2, alt=ALT)
def draw(*panels):
    words = ("an unknot", "an unknot with a zigzag", "a right trefoil", "a left trefoil")
    for c, (S, *_), w in zip(panels, FRONTS, words):
        for i, s in enumerate(S):
            gaps = [x for _, back, x in crossings(S) if back == i]
            keep = np.ones(len(s), bool)
            for x in gaps:
                keep &= np.abs(s[:, 0] - x) > 0.13
            for run in np.split(np.arange(len(s)), np.nonzero(np.diff(keep))[0] + 1):
                if keep[run[0]]:
                    c.path(s[run], color="series1", width=1.3)
        c.caption = w
