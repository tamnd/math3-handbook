"""G5, Chapter 3, fig:svk-surface-words. The polygons of the surfaces with their words.

Four polygons: (a) the square with a b a^{-1} b^{-1}, the torus; (b) the disc cut into two arcs with a a, the
projective plane; (c) the square with a b a b^{-1}, the Klein bottle; (d) the regular octagon with
a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}, the surface of genus 2. In each polygon the edges are read
counterclockwise from the marked vertex, the large dot. Edge i runs from vertex i to vertex i + 1. A letter with the
exponent +1 has its arrow along the reading, with -1 against it. The program glues the tails and the heads of the
edges with the same letter by union-find, and checks that all vertices of each polygon fall into one class. It also
checks the warning of Section 3.6: the square with a b a b has two classes of vertices.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def parse(word):
    """'a b A B' or 'a_1 b_1 A_1 B_1': a capital letter is the inverse."""
    out = []
    for tok in word.split():
        out.append((tok.lower(), -1 if tok[0].isupper() else 1))
    return out


def classes(word):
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


WORDS = [parse("a b A B"), parse("a a"), parse("a b a B"), parse("a_1 b_1 A_1 B_1 a_2 b_2 A_2 B_2")]
for w in WORDS:
    assert classes(w) == 1
    assert all(sum(1 for y, _ in w if y == x) == 2 for x, _ in w)   # each letter on exactly two edges
assert classes(parse("a b a b")) == 2

ALT = ("Four polygons with arrows and letters on their edges. A square with a, b, a inverse, b inverse, the torus. A "
       "disc made of two arcs, both marked a with arrows that turn the same way, the projective plane. A square with "
       "a, b, a, b inverse, the Klein bottle. An octagon with a one, b one, a one inverse, b one inverse, a two, b "
       "two, a two inverse, b two inverse, the surface of genus two. One vertex of each is marked with a large dot.")


def tex(x):
    return x


def draw(c, word, R=1.0):
    k = len(word)
    t = np.linspace(0, 2 * np.pi, 145)[:-1]
    if k == 2:
        verts = [np.array([0.0, -R]), np.array([0.0, R])]
        c.region(np.stack([R * np.cos(t), R * np.sin(t)], axis=1), color="accent")
        c.circle((0, 0), R, color="ink", width=0.8)
        mids = [0.0, 180.0]
        for i, (x, e) in enumerate(word):
            m = mids[i]
            d = 6 * e
            p = (R * math.cos(math.radians(m - d)), R * math.sin(math.radians(m - d)))
            q = (R * math.cos(math.radians(m + d)), R * math.sin(math.radians(m + d)))
            c.arrow(p, q, width=0.9)
            c.label((R * math.cos(math.radians(m)), R * math.sin(math.radians(m))), tex(x), pos=m,
                    size="footnotesize")
    else:
        a0 = 270 - 180 / k
        verts = [np.array([R * math.cos(math.radians(a0 + 360 * i / k)), R * math.sin(math.radians(a0 + 360 * i / k))])
                 for i in range(k)]
        c.region(verts, color="accent")
        c.polygon(verts, color="ink", width=0.8)
        for i, (x, e) in enumerate(word):
            p, q = verts[i], verts[(i + 1) % k]
            if e == -1:
                p, q = q, p
            c.arrow(p + 0.42 * (q - p), p + 0.58 * (q - p), width=0.9)
            m = (verts[i] + verts[(i + 1) % k]) / 2
            ang = math.degrees(math.atan2(m[1], m[0]))
            c.label(m, tex(x), pos=ang, size="footnotesize")
    for i, v in enumerate(verts):
        c.point(v, r=2.6 if i == 0 else 1.6, color="accent" if i == 0 else "ink")


@figure("g5-svk-surface-words", size=(FULL, 1.45), panels=4, alt=ALT)
def plot(a, b, c, d):
    for cv, w in zip((a, b, c, d), WORDS):
        draw(cv, w, {2: 0.8, 4: 1.0, 8: 1.1}[len(w)])
