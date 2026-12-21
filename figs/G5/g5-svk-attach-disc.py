"""G5, Chapter 3, fig:svk-attach-disc. Attaching a disc to the figure eight along a b a^{-1} b^{-1} gives the torus.

(a) The unit disc, with its boundary cut at the angles 225, 315, 45 and 135 degrees into four arcs. Read
counterclockwise from the angle 225 degrees, they carry the letters a, b, a^{-1}, b^{-1}; the arrows show the
direction of each letter, so the arrows of a^{-1} and b^{-1} point clockwise. (b) The figure eight with its loops a
and b at x_0. The attaching map sends the four arcs of (a) round these loops. (c) The torus with a longitude a and a
meridian b, the images of the two loops. The program checks that the gluing of the word puts the four cut points into
one class, so the boundary of the disc goes to a figure eight, and that each letter appears once forward and once
backward, so the loop of the word is null in the abelianization, as it must be for a relation of Z^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

WORD = [("a", 1), ("b", 1), ("a", -1), ("b", -1)]
CUTS = [225, 315, 45, 135]
k = len(WORD)

# Edge i runs from vertex i to vertex i + 1 counterclockwise. The letter x with exponent +1 runs from its start to its
# end, with -1 from the end to the start. Glue the tails and the heads of equal letters.
parent = list(range(k))


def find(v):
    while parent[v] != v:
        v = parent[v]
    return v


seen = {}
for i, (x, e) in enumerate(WORD):
    tail, head = (i, (i + 1) % k) if e == 1 else ((i + 1) % k, i)
    if x in seen:
        t0, h0 = seen[x]
        parent[find(tail)] = find(t0)
        parent[find(head)] = find(h0)
    else:
        seen[x] = (tail, head)
assert len({find(v) for v in range(k)}) == 1
for x in "ab":
    assert sum(e for y, e in WORD if y == x) == 0

ALT = ("Three pictures. On the left a disc whose boundary circle is cut by four dots into four arcs, marked a, b, a "
       "inverse and b inverse, with arrows. In the middle a figure eight with loops a and b. On the right a torus, "
       "a ring shape, with a curve a that runs once round the ring and a curve b that runs once round the tube.")


def ring_ellipse(c, cx, cy, rx, ry, a0, a1, **kw):
    t = np.radians(np.linspace(a0, a1, 90))
    c.path(np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1), **kw)


@figure("g5-svk-attach-disc", size=(FULL * 0.95, 1.45), panels=3, ratios=(1.0, 1.25, 1.25), alt=ALT)
def plot(a, b, c):
    a.circle((0, 0), 1.0, color="ink", width=0.6)
    t = np.linspace(0, 2 * np.pi, 145)[:-1]
    a.region(np.stack([np.cos(t), np.sin(t)], axis=1), color="accent")
    for i, (x, e) in enumerate(WORD):
        a0, a1 = CUTS[i], CUTS[(i + 1) % k]
        if a1 < a0:
            a1 += 360
        mid = (a0 + a1) / 2
        d = 6 * e
        p = (math.cos(math.radians(mid - d)), math.sin(math.radians(mid - d)))
        q = (math.cos(math.radians(mid + d)), math.sin(math.radians(mid + d)))
        a.arrow(p, q, color="ink", width=0.9)
        a.label((1.0 * math.cos(math.radians(mid)), 1.0 * math.sin(math.radians(mid))),
                x if e == 1 else x + "^{-1}", pos=mid, size="footnotesize")
    for ang in CUTS:
        a.point((math.cos(math.radians(ang)), math.sin(math.radians(ang))), r=1.8, color="accent")
    a.label((0, 0), "D^2", pos="center", size="footnotesize")

    R = 0.62
    for sgn, x in ((-1, "a"), (1, "b")):
        b.circle((sgn * R, 0), R, color="accent", width=1.2)
        b.arrow((sgn * R - 0.01, R), (sgn * R + 0.01, R), color="accent", width=1.0)
        b.label((sgn * R, R), x, pos="above", size="footnotesize")
    b.point((0, 0), "x_0", pos="below", r=1.8, size="footnotesize", halo=True)
    b.arrow((-1.75, 0), (-1.38, 0), width=0.6)
    b.label((-1.565, 0), r"\varphi", pos="above", size="footnotesize")

    c.arrow((-1.75, 0), (-1.38, 0), width=0.6)
    ring_ellipse(c, 0, 0, 1.15, 0.62, 0, 360, color="ink", width=0.8)
    ring_ellipse(c, 0, 0.06, 0.48, 0.2, 200, 340, color="ink", width=0.8)
    ring_ellipse(c, 0, -0.08, 0.40, 0.15, 25, 155, color="ink", width=0.8)
    ring_ellipse(c, 0, 0, 0.82, 0.42, 0, 360, color="accent", width=1.1)
    c.arrow((-0.82, 0.01), (-0.82, -0.01), color="accent", width=1.0)
    c.label((-0.82, 0), "a", pos="right", size="footnotesize")
    ring_ellipse(c, 0.35, -0.37, 0.08, 0.215, 90, 270, color="accent", width=1.1)
    ring_ellipse(c, 0.35, -0.37, 0.08, 0.215, -90, 90, color="accent", width=0.8, dash="dashed")
    c.arrow((0.27, -0.36), (0.27, -0.38), color="accent", width=1.0)
    c.label((0.35, -0.59), "b", pos="below", size="footnotesize")
    c.label((0, 0.62), "T^2", pos="above", size="footnotesize")
