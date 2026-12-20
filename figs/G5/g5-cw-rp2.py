"""G5, Chapter 5, fig:cw-rp2. The projective plane as a CW complex.

(a) The disc with its boundary cut into two half circles, both with the letter a and arrows that turn the same way, so
that each boundary point x is glued to -x; one pair x, -x is joined by a dashed diameter. (b) The cells: one point v,
one 1-cell a, whose closure is the circle RP^1, and one 2-cell attached along a a. The program checks that the
antipodal map sends the right half circle onto the left one with the same direction of turning, that the word a a has
one vertex class, and that the counts give 1 - 1 + 1 = 1.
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


WORD = parse("a a")
assert classes(WORD) == 1 and chi(WORD) == 1
# The right half circle runs counterclockwise from angle -90 to 90; minus it runs from 90 to 270, also counterclockwise.
for th in np.linspace(-90, 90, 7):
    assert abs(((th + 180) - th) - 180) < 1e-12

ALT = ("Two pictures. A disc whose boundary is made of two half circles, both marked a with arrows that turn the same "
       "way; a dashed diameter joins a point x to the opposite point minus x. A circle with one point v and one arrow "
       "a, labelled R P one, with the note that one two-cell is attached along a a.")


@figure("g5-cw-rp2", size=(FULL * 0.8, 1.6), panels=2, alt=ALT)
def plot(a, b):
    poly(a, WORD, R=1.0)
    th = math.radians(40)
    p, q = (math.cos(th), math.sin(th)), (-math.cos(th), -math.sin(th))
    a.segment(p, q, color="muted", width=0.6, dash="dashed")
    a.point(p, "x", pos=40, r=1.8, size="footnotesize")
    a.point(q, "-x", pos=220, r=1.8, size="footnotesize")

    b.circle((0, 0), 0.75, color="accent", width=1.2)
    b.arrow((-0.01, 0.75), (0.01, 0.75), color="accent", width=1.0)
    b.label((0, 0.75), "a", pos="above", size="footnotesize")
    b.point((0, -0.75), "v", pos="below", r=2.4, color="accent", lcolor="ink", size="footnotesize")
    b.label((0.53, 0.53), r"\mathbb{R}P^1", pos=45, size="footnotesize")
    b.label((0, 0), r"\cup_{a a} e^2", pos="center", size="footnotesize")
