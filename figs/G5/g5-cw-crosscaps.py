"""G5, Chapter 5, fig:cw-crosscaps. From a handle and a cross-cap to three cross-caps.

Five hexagons, each with its word under it: c c a b a^{-1} b^{-1}, c a b c b a, z z b c b c^{-1},
y y c^{-1} z z c^{-1} and x x z z y^{-1} y^{-1}. The arrow at the left of panels (b) to (e) stands for one move of the
lemma on a twisted pair. The program applies the move x A x B -> y y A B^{-1} to the words, after the cyclic shifts of
the text, and checks that it gives the next word; it also checks that all five words have one vertex class, so
chi = -1.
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


WORDS = ["c c a b A B", "c a b c b a", "z z b c b C", "y y C z z C", "x x z z Y Y"]
CAPS = [r"c c a b a^{-1} b^{-1}", "c a b c b a", r"z z b c b c^{-1}", r"y y c^{-1} z z c^{-1}",
        r"x x z z y^{-1} y^{-1}"]


def inv(w):
    return [(x, -e) for x, e in reversed(w)]


def move(w, new):
    """x A x B -> new new A B^{-1}, for the twisted pair whose first letter is w[0]."""
    x = w[0]
    j = next(i for i in range(1, len(w)) if w[i] == x)
    A, B = w[1:j], w[j + 1:]
    return [(new, 1), (new, 1)] + A + inv(B)


W = [parse(w) for w in WORDS]
assert move(parse("c a b c b a"), "c") == W[0]      # lem:cw-twisted read backward
assert move(parse("a b c b a c"), "z") == W[2]
assert move(parse("b C z z b c"), "y") == W[3]
assert move(parse("C z z C y y"), "x") == W[4]
assert all(classes(w) == 1 and chi(w) == -1 for w in W)

ALT = ("Five hexagons in a row, with arrows between them. Their words are c c a b a inverse b inverse; c a b c b a; "
       "z z b c b c inverse; y y c inverse z z c inverse; and x x z z y inverse y inverse.")


@figure("g5-cw-crosscaps", size=(FULL, 1.35), panels=5, ratios=(1.0, 1.25, 1.25, 1.25, 1.25), alt=ALT)
def plot(*cs):
    for k, (cv, w, cap) in enumerate(zip(cs, W, CAPS)):
        poly(cv, w, R=0.9, size="scriptsize")
        if k:
            cv.arrow((-1.55, 0), (-1.2, 0), width=0.6)
        cv.caption = f"${cap}$"
