"""C7, Chapter 9, fig:subm-extension. The Lovász extension of two functions on two elements, over the unit square.

The program computes the extension from the order of the entries, and tests the mean of the two corners (1, 0) and (0, 1)."""

from mhb.figlib import FULL, figure

LEFT = {0: 0, 1: 1.1, 2: 1.1, 3: 0.5}
RIGHT = {0: 0, 1: 0.35, 2: 0.35, 3: 1.4}


def hat(f, w):
    first = 0 if w[0] >= w[1] else 1
    return (w[first] - w[1 - first]) * f[1 << first] + w[1 - first] * f[3]


for f, below in ((LEFT, True), (RIGHT, False)):
    middle, mean = hat(f, (0.5, 0.5)), (f[1] + f[2]) / 2
    assert (middle < mean) == below == (f[1] + f[2] > f[0] + f[3])
    assert all(hat(f, (k & 1, k >> 1)) == f[k] for k in f)

ALT = ("Two graphs over the unit square with the axes w_1 and w_2. Each graph consists of two triangles that meet on the line above the "
       "diagonal from (0, 0) to (1, 1). In the left graph the corners above (1, 0) and (0, 1) are high and the common line is lower, so the "
       "graph is a valley. In the right graph the common line is higher than the two other corners, so the graph is a ridge.")


def draw(c, f):
    p = {k: (k & 1, k >> 1, f[k]) for k in f}
    g = {k: (k & 1, k >> 1, 0) for k in f}
    for a, b in ((0, 1), (1, 3), (3, 2), (2, 0), (0, 3)):
        c.segment3(g[a], g[b], color="muted", width=0.7, dash="dotted" if (a, b) == (0, 3) else "solid")
    for k in (1, 2, 3):
        c.segment3(g[k], p[k], color="muted", width=0.7, dash="dashed")
    c.polygon3([p[0], p[2], p[3]], k=0.8, opacity=0.75, edge=None)
    c.polygon3([p[0], p[1], p[3]], k=0.55, opacity=0.75, edge=None)
    for a, b in ((0, 1), (1, 3), (3, 2), (2, 0)):
        c.segment3(p[a], p[b], color="ink", width=1.0)
    c.segment3(p[0], p[3], color="accent", width=2.0)
    for k, name, pos in ((0, r"\emptyset", "above"), (1, r"\{1\}", "left"), (2, r"\{2\}", "right"), (3, r"\{1,2\}", "above" if f is RIGHT else "below right")):
        c.point(p[k], name, pos=pos, color="ink", size="footnotesize")


@figure("c7-subm-extension", size=(FULL, 2.2), panels=2, view=(28, 24), alt=ALT)
def extension(left, right):
    draw(left, LEFT)
    draw(right, RIGHT)
