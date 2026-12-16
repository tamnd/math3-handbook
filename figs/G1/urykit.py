"""The dyadic construction of the Urysohn lemma on a grid of pixels, for G1, Chapter 7.

This is the construction of examples/G1/urysohn (alg:ury-dyadic) in Python, with the same sets. Two pixels are
neighbours when they differ by at most 1 in each coordinate, the closure of a set adds the neighbours of its pixels,
and P is well inside Q when the closure of P lies in Q. Between(P, Q) takes the pixels nearer to P than to the
complement of Q. U[2^n] is the complement of B and U[0] is the closure of A. levels(n) gives each pixel the least k with the pixel in U[k], or 2^n, so that f = level / 2^n.
The function check() asserts the facts that the Go tests assert: f = 0 on A, f = 1 on B, each U[k] is well inside
U[k + 1], and neighbours differ by one step of 1/2^n at most.
"""

import numpy as np

W, H = 120, 60
YY, XX = np.mgrid[0:H, 0:W]
A = (XX - 30) ** 2 + (YY - 30) ** 2 <= 12 ** 2
R2 = (XX - 88) ** 2 + (YY - 30) ** 2
B = (R2 <= 6 ** 2) | ((R2 >= 20 ** 2) & (R2 <= 23 ** 2))


def closure(s):
    c = s.copy()
    p = np.pad(s, 1)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            c |= p[1 + dy:1 + dy + H, 1 + dx:1 + dx + W]
    return c


def dist(s):
    """Steps to the nearest pixel of s, a step going to a neighbour (the max distance on the grid)."""
    big = W + H
    d = np.where(s, 0, big)
    while True:
        p = np.pad(d, 1, constant_values=big)
        e = d.copy()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                e = np.minimum(e, p[1 + dy:1 + dy + H, 1 + dx:1 + dx + W] + 1)
        e = np.minimum(e, big)
        if (e == d).all():
            return d
        d = e


def inside(p, q):
    return not (closure(p) & ~q).any()


def between(p, q):
    u = dist(p) < dist(~q)
    assert inside(p, u) and inside(u, q)
    return u


def levels(n):
    m = 2 ** n
    u = [None] * (m + 1)
    u[m] = ~B
    u[0] = closure(A)
    assert inside(u[0], u[m])
    for k in range(1, n + 1):
        step = m >> k
        for i in range(step, m, 2 * step):
            u[i] = between(u[i - step], u[i + step])
    lev = np.full((H, W), m)
    for k in range(m - 1, -1, -1):
        lev[u[k]] = k
    return lev, u


def check(n):
    lev, u = levels(n)
    m = 2 ** n
    assert (lev[A] == 0).all() and (lev[B] == m).all()
    assert all(inside(u[k], u[k + 1]) for k in range(m))
    jump = max(np.abs(np.diff(lev, axis=0)).max(), np.abs(np.diff(lev, axis=1)).max(),
               np.abs(lev[1:, 1:] - lev[:-1, :-1]).max(), np.abs(lev[1:, :-1] - lev[:-1, 1:]).max())
    assert jump == 1
    return lev, u


def runs(mask):
    """The set as rectangles: in each row, the maximal runs of pixels in the set, as (x0, x1, y)."""
    out = []
    for y in range(H):
        row = mask[y]
        x = 0
        while x < W:
            if row[x]:
                x0 = x
                while x < W and row[x]:
                    x += 1
                out.append((x0, x, y))
            else:
                x += 1
    return out


def boundary(mask):
    """The edges between pixels in the set and pixels out of it, joined along rows and columns, as segments in
    pixel corner coordinates."""
    segs = []
    p = np.pad(mask, 1)
    for y in range(H + 1):            # horizontal edges at height y, between rows y - 1 and y
        diff = p[y, 1:-1] != p[y + 1, 1:-1]
        x = 0
        while x < W:
            if diff[x]:
                x0 = x
                while x < W and diff[x]:
                    x += 1
                segs.append(((x0, y), (x, y)))
            else:
                x += 1
    for x in range(W + 1):
        diff = p[1:-1, x] != p[1:-1, x + 1]
        y = 0
        while y < H:
            if diff[y]:
                y0 = y
                while y < H and diff[y]:
                    y += 1
                segs.append(((x, y0), (x, y)))
            else:
                y += 1
    return segs
