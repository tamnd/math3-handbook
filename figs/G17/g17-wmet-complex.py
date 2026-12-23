"""G17, Chapter 1, fig:wmet-complex.

(a) The presentation complex of the group with generators x, y and the relator xyx^-1y^-1, as a square with glued
sides. (b) A part of the Cayley complex, the square tiling of the plane, with the disc that the relator bounds at g.
"""

from mhb.figlib import FULL, figure, tint

STEP = {"x": (1, 0), "y": (0, 1), "X": (-1, 0), "Y": (0, -1)}


def loop(start, word):
    pts = [start]
    for s in word:
        pts.append((pts[-1][0] + STEP[s][0], pts[-1][1] + STEP[s][1]))
    return pts


G = (1, 1)
LOOP = loop(G, "xyXY")
assert LOOP[-1] == G and len(set(LOOP)) == 4
W, H = 4, 3

ALT = ("Left: a shaded square with one dot at each corner. Its lower and upper sides carry arrows to the right marked "
       "x, its left and right sides carry arrows up marked y. Right: a grid of four by three squares. One square is "
       "shaded, its lower left corner is marked g, and arrows run round it.")


def mid(c, p, q, **kw):
    """The segment from p to q with an arrow tip a little after its middle."""
    m = tuple(u + 0.6 * (v - u) for u, v in zip(p, q))
    c.path([p, q], **kw)
    c.path([p, m], arrow="->", **kw)


@figure("g17-wmet-complex", size=(FULL, 2.35), panels=2, ratios=[1, 1.45], alt=ALT)
def cayley_complex(a, b):
    corners = [(0, 0), (1, 0), (1, 1), (0, 1)]
    a.path(corners, color=None, closed=True, fill=tint("accent", 0.8))
    for p, q, name, pos in (((0, 0), (1, 0), "x", "below"), ((0, 1), (1, 1), "x", "above"),
                            ((0, 0), (0, 1), "y", "left"), ((1, 0), (1, 1), "y", "right")):
        mid(a, p, q, color="ink", width=1.0)
        a.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), name, pos=pos, gap=4.0)
    for p in corners:
        a.point(p, r=2.4)
    a.label((0.5, 0.5), "r", pos="center")
    b.path(LOOP[:-1], color=None, closed=True, fill=tint("accent", 0.8))
    for i in range(W + 1):
        b.path([(i, 0), (i, H)], color="muted", width=0.6)
    for j in range(H + 1):
        b.path([(0, j), (W, j)], color="muted", width=0.6)
    for p, q in zip(LOOP, LOOP[1:]):
        mid(b, p, q, color="accent", width=1.4)
    for i in range(W + 1):
        for j in range(H + 1):
            b.point((i, j), r=1.7)
    b.label(G, "g", pos="below left", gap=2.5)
    b.label((1.5, 1.5), "D_{g,r}", pos="center")
    b.label((1.5, 1), "x", pos="below", size="footnotesize", gap=3.5)
    b.label((2, 1.5), "y", pos="right", size="footnotesize", gap=3.5)
    a.caption = "the presentation complex"
    b.caption = "the Cayley complex"
