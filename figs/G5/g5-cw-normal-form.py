"""G5, Chapter 5, fig:cw-normal-form. The move of the lemma on a twisted pair, on the hexagon x a b x b a.

(a) The hexagon x a b x b a read counterclockwise from the large dot, with the arc y from the end of the first x to the
end of the second x. (b) The two pieces a b x y^{-1} and, flipped over, x^{-1} a^{-1} b^{-1} y^{-1}, drawn so that the
two edges x face each other; each is shifted cyclically so that x is the right side of the first and the left side of
the second. (c) The hexagon y y a b a^{-1} b^{-1}. The program checks the words of the pieces against the cut, that
the pasting gives y y a b a^{-1} b^{-1} after a cyclic shift and the renaming of y^{-1}, and that chi is kept.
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


HEX = parse("x a b x b a")
P1 = parse("b x Y a")          # the piece a b x y^{-1}, shifted
P2 = parse("A B Y X")          # the inverse of the piece y b a x, shifted
OUT = parse("y y a b A B")


def inv(w):
    return [(x, -e) for x, e in reversed(w)]


def shift(w, k):
    return w[k:] + w[:k]


assert shift(P1, 3) == parse("a b x Y")
assert inv(parse("y b a x")) == shift(P2, 3) or inv(parse("y b a x")) == parse("X A B Y")
# paste x Y a b with X A B Y along x: Y a b A B Y, then shift and rename y^{-1} as y
pasted = parse("Y a b") + parse("A B Y")
pasted = shift(pasted, 5)
assert [(x, -e) if x == "y" else (x, e) for x, e in pasted] == OUT
assert chi(HEX) == chi(OUT) == -1

ALT = ("Three pictures. A hexagon with the sides x, a, b, x, b, a and a dashed arc y across it. Two squares side by "
       "side, one with b, x, y inverse, a and one with a inverse, b inverse, y inverse, x inverse, the two sides x "
       "facing each other. A hexagon with the sides y, y, a, b, a inverse, b inverse.")


@figure("g5-cw-normal-form", size=(FULL * 0.95, 1.55), panels=3, ratios=(1.0, 1.5, 1.0), alt=ALT)
def plot(a, b, c):
    v = poly(a, HEX, R=1.0)
    a.segment(v[1], v[4], color="accent", width=1.1, dash="dashed")
    a.arrow(v[1] + 0.45 * (v[4] - v[1]), v[1] + 0.55 * (v[4] - v[1]), color="accent", width=1.0)
    a.label(v[1] + 0.5 * (v[4] - v[1]), "y", pos=30, size="footnotesize")

    poly(b, P1, R=0.75, center=(-1.0, 0), a0=225)
    poly(b, P2, R=0.75, center=(1.0, 0), a0=225)

    poly(c, OUT, R=1.0)
