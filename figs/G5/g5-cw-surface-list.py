"""G5, Chapter 5, fig:cw-surface-list. The first surfaces of the list.

(a) The sphere. (b) The torus M_1. (c) The surface M_2 of genus 2. (d) The projective plane N_1, as the disc a a with
antipodal boundary points glued. (e) The Klein bottle N_2, as a tube that passes through its own wall: the neck rises
from the bulb, bends over, goes down outside and enters the bulb through the wall, where a small ellipse marks the
crossing; the part inside is dashed and opens into the bottom of the bulb. The program checks the Euler characteristics
of the words 2, 0, -2, 1 and 0, and that the tube of (e) crosses the wall of the bulb.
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


WORDS = {"S^2": "a A", "M_1": "a b A B", "M_2": "a b A B c d C D", "N_1": "a a", "N_2": "a b a B"}
assert [chi(parse(w)) for w in WORDS.values()] == [2, 0, -2, 1, 0]

ALT = ("Five pictures in a row. A sphere. A torus, a ring with one hole. A surface with two holes. A disc whose "
       "boundary is two half circles marked a with arrows that turn the same way. A Klein bottle: a bulb whose neck "
       "bends over, goes down and passes through the wall of the bulb into its inside.")


def bez(P, n=60):
    P = np.array(P, float)
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t ** 2 * P[2] + t ** 3 * P[3]


WN = 0.12
LINE = np.vstack([bez([(0, 0.5), (0, 1.45), (1.3, 1.45), (1.2, 0.35)]),
                  bez([(1.2, 0.35), (1.15, -0.3), (0.0, 0.1), (0.0, -0.5)])[1:]])
BULB = np.vstack([bez([(-WN, 0.5), (-WN, 0.1), (-0.65, 0.2), (-0.65, -0.25)]),
                  np.stack([0.65 * np.cos(np.linspace(np.pi, 2 * np.pi, 60)),
                            -0.25 + 0.6 * np.sin(np.linspace(np.pi, 2 * np.pi, 60))], axis=1)[1:],
                  bez([(0.65, -0.25), (0.65, 0.2), (WN, 0.1), (WN, 0.5)])[1:]])


def inside(p, poly_pts):
    x, y = p
    n, s = len(poly_pts), False
    for i in range(n):
        (x1, y1), (x2, y2) = poly_pts[i], poly_pts[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            s = not s
    return s


def offsets(line, w):
    d = np.gradient(line, axis=0)
    nrm = np.stack([-d[:, 1], d[:, 0]], axis=1)
    nrm /= np.linalg.norm(nrm, axis=1)[:, None]
    return line + w * nrm, line - w * nrm


INS = [inside(p, BULB) for p in LINE]
assert not INS[5] and INS[-1] and any(INS[i] != INS[i + 1] for i in range(20, len(LINE) - 1))


def runs(pts, flags):
    out, cur, f0 = [], [pts[0]], flags[0]
    for p, f in zip(pts[1:], flags[1:]):
        cur.append(p)
        if f != f0:
            out.append((f0, cur))
            cur, f0 = [p], f
    out.append((f0, cur))
    return out


def klein(c):
    c.path(BULB, color="ink", width=0.8)
    for side in offsets(LINE, WN):
        for fl, seg in runs(side, [inside(p, BULB) for p in side]):
            if len(seg) > 1:
                c.path(seg, color="ink", width=0.8 if not fl else 0.6, dash="dashed" if fl else "solid")
    k = next(i for i in range(20, len(LINE) - 1) if INS[i] != INS[i + 1])
    p = LINE[k]
    d = LINE[k + 1] - LINE[k - 1]
    ang = math.atan2(d[1], d[0]) + math.pi / 2
    t = np.linspace(0, 2 * np.pi, 60)
    e = np.stack([p[0] + WN * np.cos(t) * math.cos(ang) - 0.04 * np.sin(t) * math.sin(ang),
                  p[1] + WN * np.cos(t) * math.sin(ang) + 0.04 * np.sin(t) * math.cos(ang)], axis=1)
    c.path(e, color="ink", width=0.6)
    end = LINE[-1]
    for s in (-1, 1):
        c.path(bez([(end[0] + s * WN, end[1]), (end[0] + s * WN, end[1] - 0.15), (s * 0.3, -0.7),
                    (s * 0.4, -0.78)]), color="ink", width=0.6, dash="dashed")


def sphere(c):
    c.circle((0, 0), 0.8, color="ink", width=0.8)
    t = np.radians(np.linspace(180, 360, 90))
    c.path(np.stack([0.8 * np.cos(t), 0.22 * np.sin(t)], axis=1), color="muted", width=0.5)
    t = np.radians(np.linspace(0, 180, 90))
    c.path(np.stack([0.8 * np.cos(t), 0.22 * np.sin(t)], axis=1), color="muted", width=0.5, dash="dashed")


@figure("g5-cw-surface-list", size=(FULL, 1.45), panels=5, ratios=(0.85, 1.1, 1.6, 0.85, 1.0), alt=ALT)
def plot(a, b, c, d, e):
    sphere(a)
    torus(b, 0, 0, 0.8)
    genus_two(c, 0, 0, 0.8)
    poly(d, parse("a a"), R=0.8)
    klein(e)
    for cv, name in zip((a, b, c, d, e), WORDS):
        cv.caption = f"${name}$"
