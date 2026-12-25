"""G5, Chapter 5, fig:cw-opening. The torus built from its cells.

(a) One point v, the 0-skeleton. (b) Two loops a and b at v, the 1-skeleton, which is the figure eight. (c) The square
with the word a b a^{-1} b^{-1}, and an arrow to the torus that its gluing gives. The program checks that the gluing
of the square puts its four corners into one class, the point v, and that the counts of cells give 1 - 2 + 1 = 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def parse(word):
    """'a b A B': a capital letter is the inverse of the small one."""
    return [(t.lower(), -1 if t[0].isupper() else 1) for t in word.split()]


def classes(word):
    """The number of vertex classes of the polygon of the word, by union-find on the ends of equal letters."""
    k = len(word)
    parent = list(range(k))

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    seen = {}
    for i, (x, e) in enumerate(word):
        tail, head = (i, (i + 1) % k) if e == 1 else ((i + 1) % k, i)
        if x in seen:
            t0, h0 = seen[x]
            parent[find(tail)] = find(t0)
            parent[find(head)] = find(h0)
        else:
            seen[x] = (tail, head)
    return len({find(v) for v in range(k)})


def chi(word):
    """V - E + F of the polygon of the word: each letter occurs twice, so it is one edge."""
    return classes(word) - len(word) // 2 + 1


def poly(c, word, R=1.0, center=(0.0, 0.0), a0=None, fill=True, size="footnotesize", dots=True):
    """The polygon of the word, read counterclockwise from vertex 0. A letter with the exponent -1 has its arrow
    against the reading. Two letters give a disc cut into two arcs."""
    k = len(word)
    cx, cy = center
    if k == 2:
        t = np.linspace(0, 2 * np.pi, 145)[:-1]
        verts = [np.array([cx, cy - R]), np.array([cx, cy + R])]
        if fill:
            c.region(np.stack([cx + R * np.cos(t), cy + R * np.sin(t)], axis=1), color="accent")
        c.circle((cx, cy), R, color="ink", width=0.8)
        for i, (x, e) in enumerate(word):
            m = (0.0, 180.0)[i]
            d = 6 * e
            p = (cx + R * math.cos(math.radians(m - d)), cy + R * math.sin(math.radians(m - d)))
            q = (cx + R * math.cos(math.radians(m + d)), cy + R * math.sin(math.radians(m + d)))
            c.arrow(p, q, width=0.9)
            c.label((cx + R * math.cos(math.radians(m)), cy + R * math.sin(math.radians(m))), x, pos=m, size=size)
    else:
        if a0 is None:
            a0 = 270 - 180 / k
        verts = [np.array([cx + R * math.cos(math.radians(a0 + 360 * i / k)),
                           cy + R * math.sin(math.radians(a0 + 360 * i / k))]) for i in range(k)]
        if fill:
            c.region(verts, color="accent")
        c.polygon(verts, color="ink", width=0.8)
        for i, (x, e) in enumerate(word):
            p, q = verts[i], verts[(i + 1) % k]
            if e == -1:
                p, q = q, p
            c.arrow(p + 0.42 * (q - p), p + 0.58 * (q - p), width=0.9)
            m = (verts[i] + verts[(i + 1) % k]) / 2
            c.label(m, x, pos=math.degrees(math.atan2(m[1] - cy, m[0] - cx)), size=size)
    if dots:
        for i, v in enumerate(verts):
            c.point(v, r=2.4 if i == 0 else 1.5, color="accent" if i == 0 else "ink")
    return verts


def ring_ellipse(c, cx, cy, rx, ry, a0, a1, **kw):
    t = np.radians(np.linspace(a0, a1, 90))
    c.path(np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1), **kw)


def holes(c, cx, cy, s):
    """The hole of a handle: the lower lip and the upper lip."""
    ring_ellipse(c, cx, cy + 0.06 * s, 0.42 * s, 0.17 * s, 200, 340, color="ink", width=0.8)
    ring_ellipse(c, cx, cy - 0.07 * s, 0.34 * s, 0.12 * s, 25, 155, color="ink", width=0.8)


def torus(c, cx, cy, s=1.0):
    ring_ellipse(c, cx, cy, 1.1 * s, 0.6 * s, 0, 360, color="ink", width=0.8)
    holes(c, cx, cy, s)


def genus_two(c, cx, cy, s=1.0):
    """The outline of the union of two ellipses, with a hole in each."""
    E = [(cx - 0.8 * s, 0.9 * s, 0.55 * s), (cx + 0.8 * s, 0.9 * s, 0.55 * s)]

    def inside(p, e):
        return ((p[0] - e[0]) / e[1]) ** 2 + ((p[1] - cy) / e[2]) ** 2 < 1 - 1e-9

    for j, e in enumerate(E):
        t = np.linspace(0, 2 * np.pi, 361)
        pts = np.stack([e[0] + e[1] * np.cos(t), cy + e[2] * np.sin(t)], axis=1)
        run = []
        for p in pts:
            if inside(p, E[1 - j]):
                if len(run) > 1:
                    c.path(run, color="ink", width=0.8)
                run = []
            else:
                run.append(p)
        if len(run) > 1:
            c.path(run, color="ink", width=0.8)
        holes(c, e[0], cy, 0.85 * s)
    return E


WORD = parse("a b A B")
assert classes(WORD) == 1
assert chi(WORD) == 0 == 1 - 2 + 1

ALT = ("Three pictures. On the left one point v. In the middle two loops a and b that meet at v, a figure eight. On "
       "the right a square with arrows a, b, a inverse and b inverse on its sides, and an arrow from the square to a "
       "torus, a ring shape, with a point v.")


@figure("g5-cw-opening", size=(FULL * 0.95, 1.45), panels=3, ratios=(0.5, 1.1, 2.3), alt=ALT)
def plot(a, b, c):
    a.view(-0.5, 0.5, -0.7, 0.7)
    a.point((0, 0), "v", pos="below", r=2.4, color="accent", lcolor="ink", size="footnotesize")

    R = 0.55
    for sgn, x in ((-1, "a"), (1, "b")):
        b.circle((sgn * R, 0), R, color="ink", width=1.0)
        b.arrow((sgn * R - 0.01, R), (sgn * R + 0.01, R), width=1.0)
        b.label((sgn * R, R), x, pos="above", size="footnotesize")
    b.point((0, 0), r=2.4, color="accent")
    b.label((0, -0.43), "v", pos="center", size="footnotesize")

    poly(c, WORD, R=0.85, center=(-1.25, 0))
    c.arrow((-0.25, 0), (0.25, 0), width=0.6)
    torus(c, 1.45, 0, 0.95)
    c.point((1.45, -0.57), "v", pos="below", r=2.4, color="accent", lcolor="ink", size="footnotesize")
