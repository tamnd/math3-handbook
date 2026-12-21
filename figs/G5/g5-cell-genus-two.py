"""G5, Chapter 8, fig:cell-genus-two. The surface of genus 2 as a CW complex.

(a) The regular octagon with corners at the angles 112.5 - 45 k degrees (k = 0, ..., 7), so that the sides run
clockwise from the top left. Side k carries the k-th letter of the word a1 b1 a1^-1 b1^-1 a2 b2 a2^-1 b2^-1: its arrow
points along the boundary for a letter and against it for an inverse, and its name stands outside. (b) The
quotient 1-skeleton: one vertex v and four loops a1, b1, a2, b2, the petals r = 0.62 cos(3s), |s| <= pi / 6, at the
angles 45, 135, 225 and 315 degrees. The program checks that the gluing of the sides makes all eight corners one
vertex, that each letter appears once with each exponent (so d_2 = 0), and that 1 - 4 + 1 = -2.
"""

import numpy as np

from mhb.figlib import FULL, figure

WORD = [("a_1", 1), ("b_1", 1), ("a_1", -1), ("b_1", -1), ("a_2", 1), ("b_2", 1), ("a_2", -1), ("b_2", -1)]
ANG = np.radians(112.5 - 45 * np.arange(8))
CORNERS = np.stack([np.cos(ANG), np.sin(ANG)], axis=1)

# the gluing: side k runs from corner k to corner k+1; a letter starts at its tail and ends at its head
parent = list(range(8))


def find(i):
    while parent[i] != i:
        i = parent[i]
    return i


def tail_head(k):
    s, e = k, (k + 1) % 8
    return (s, e) if WORD[k][1] == 1 else (e, s)


for x in {w for w, _ in WORD}:
    ks = [k for k, (w, _) in enumerate(WORD) if w == x]
    assert len(ks) == 2 and sorted(WORD[k][1] for k in ks) == [-1, 1]
    (t1, h1), (t2, h2) = tail_head(ks[0]), tail_head(ks[1])
    parent[find(t1)] = find(t2)
    parent[find(h1)] = find(h2)
assert len({find(i) for i in range(8)}) == 1
COEF = {x: sum(e for w, e in WORD if w == x) for x in {w for w, _ in WORD}}
assert all(v == 0 for v in COEF.values())
assert 1 - 4 + 1 == -2

ALT = ("Two pictures. Left: an octagon whose sides carry the labels a one, b one, a one, b one, a two, b two, a two, "
       "b two, with arrows that make the word a one b one a one inverse b one inverse a two b two a two inverse b two "
       "inverse; all eight corners are dots. Right: one vertex v with four loops a one, b one, a two, b two, like four "
       "petals.")


@figure("g5-cell-genus-two", size=(FULL * 0.85, 1.85), panels=2, alt=ALT)
def plot(a, b):
    a.region(CORNERS, color="accent", k=0.9)
    for k, (w, e) in enumerate(WORD):
        p, q = CORNERS[k], CORNERS[(k + 1) % 8]
        a.segment(p, q, color="ink", width=0.9)
        m = (p + q) / 2
        u = (q - p) * 0.12 * e
        a.arrow(m - u, m + u, color="accent", width=1.2)
        a.label(m * 1.16, w, pos="center", size="footnotesize", halo=True)
    for p in CORNERS:
        a.point(p, r=2.0)
    a.label((0, 0), "e", pos="center", size="footnotesize")
    a.view(-1.3, 1.3, -1.3, 1.3)

    b.point((0, 0), r=2.2)
    b.label((0, -0.12), "v", pos="below", size="footnotesize")
    for k, w in enumerate(["a_1", "b_1", "a_2", "b_2"]):
        th = np.radians(45 + 90 * k)
        s = np.linspace(-np.pi / 6, np.pi / 6, 80)
        r = 0.62 * np.cos(3 * s)
        loop = np.stack([r * np.cos(s), r * np.sin(s)], axis=1)
        rot = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
        pts = loop @ rot.T
        b.path(pts, color="accent", width=1.2)
        b.arrow(pts[38], pts[42], color="accent", width=1.2)
        b.label(0.75 * np.array([np.cos(th), np.sin(th)]), w, pos="center", size="footnotesize", halo=True)
    b.view(-1.0, 1.0, -1.0, 1.0)
