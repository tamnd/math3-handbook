"""Helpers for the figures of G8, Chapter 12 (boch): level lines on triangles, and the method of conjugate gradients.

A function is given by its values at the corners of triangles and is linear on each of them. Its level lines are then straight in
each triangle, and `levels` joins these pieces to curves.
"""

import numpy as np


def grid_triangles(m, n):
    """The two triangles of each cell of a grid of (m + 1) x (n + 1) nodes, where the node (i, j) has the number i (n + 1) + j."""
    i, j = np.meshgrid(np.arange(m), np.arange(n), indexing="ij")
    a = (i * (n + 1) + j).ravel()
    b, c, d = a + n + 1, a + n + 2, a + 1
    return np.vstack([np.stack([a, b, c], axis=1), np.stack([a, c, d], axis=1)])


def levels(points, triangles, values, c):
    """The curves values = c, as a list of arrays of points."""
    v = np.asarray(values, float) - c
    v = np.where(v == 0, 1e-13, v)
    P = np.asarray(points, float)
    s = v[triangles] > 0
    ends, where = {}, {}
    for t in triangles[(s.any(axis=1)) & (~s.all(axis=1))]:
        keys = []
        for a, b in ((0, 1), (1, 2), (2, 0)):
            p, q = sorted((int(t[a]), int(t[b])))
            if (v[p] > 0) != (v[q] > 0):
                w = v[p] / (v[p] - v[q])
                where[p, q] = P[p] + w * (P[q] - P[p])
                keys.append((p, q))
        ends.setdefault(keys[0], []).append(keys[1])
        ends.setdefault(keys[1], []).append(keys[0])
    out, used = [], set()
    for start in sorted(ends, key=lambda k: (len(ends[k]), k)):
        if start in used:
            continue
        line, k = [start], start
        used.add(start)
        while True:
            rest = [x for x in ends[k] if x not in used]
            if not rest:
                break
            k = rest[0]
            used.add(k)
            line.append(k)
        if len(line) > 2 and line[0] in ends[line[-1]]:
            line.append(line[0])
        out.append(np.array([where[x] for x in line]))
    return out


def thin(line, step):
    """The points of the curve at distances of about step."""
    out, last = [line[0]], 0.0
    for p, q in zip(line[:-1], line[1:]):
        last += np.linalg.norm(q - p)
        if last >= step:
            out.append(q)
            last = 0.0
    if np.linalg.norm(out[-1] - line[-1]) > 1e-12:
        out.append(line[-1])
    return np.array(out)


def conjugate(A, b, tol=1e-11):
    """The solution x of A(x) = b for a symmetric map A that is not negative, and the number of steps."""
    x, r = np.zeros_like(b), b.copy()
    d, rr, k = r.copy(), float(r @ r), 0
    while rr > tol * tol:
        q = A(d)
        a = rr / float(d @ q)
        x += a * d
        r -= a * q
        new = float(r @ r)
        d = r + new / rr * d
        rr, k = new, k + 1
        assert k < 20000
    return x, k
