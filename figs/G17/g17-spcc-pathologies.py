"""G17, Chapter 11, fig:spcc-pathologies.

Four complexes of squares, one for each condition of a special cube complex. They are the complexes Klein, Moebius, Direct
and Inter of examples/G17/cubes/special.go. The program reads each square as a word, computes the classes of parallel
edges, and tests the four conditions as the Go program does.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


class Classes(dict):
    def find(self, x):
        while self.setdefault(x, x) != x:
            x = self[x]
        return x

    def join(self, x, y):
        self[self.find(x)] = self.find(y)


def faults(words, glue=""):
    """The numbers of the conditions that fail. Each edge is a letter, and its reverse is the capital letter."""
    vertex, parallel, joined, cross = Classes(), Classes(), set(), set()
    for w in words:
        for i in range(4):
            x, y = w[i], w[(i + 1) % 4]
            vertex.join(x.swapcase(), y)
            joined.add(frozenset((x.swapcase(), y)))
            parallel.join(x, w[(i + 2) % 4].swapcase())
    if glue:
        vertex.join(*glue)

    def wall(x):
        return frozenset((parallel.find(x), parallel.find(x.swapcase())))
    bad = set()
    for w in words:
        if wall(w[0]) == wall(w[1]):
            bad.add(1)
        cross.add(frozenset((wall(w[0]), wall(w[1]))))
    edges = sorted({y for w in words for x in w for y in (x, x.swapcase())})
    for x in edges:
        if parallel.find(x) == parallel.find(x.swapcase()):
            bad.add(2)
        for y in edges:
            if x < y and vertex.find(x) == vertex.find(y) and frozenset((x, y)) not in joined:
                if parallel.find(x) == parallel.find(y):
                    bad.add(3)
                if len(cross & {frozenset((wall(x), wall(y)))}) and wall(x) != wall(y):
                    bad.add(4)
    return sorted(bad)


assert 1 in faults(["aabb"]) and 2 not in faults(["aabb"])
assert faults(["abac"]) == [2]
assert faults(["axDW", "byEX", "czFY"], "Ca") == [3, 4]
assert faults(["aqBP", "srTQ", "tdUC"], "Pu") == [4]
ALT = ("Four pictures. First: a square whose lower and right side have a single arrow along the boundary, and whose upper and "
       "left side have a double arrow. Its two midlines have the same colour. Second: a square whose left and right side have "
       "contrary arrows, with the line that joins their midpoints. Third: a ring of three squares that is open below, and "
       "its two ends meet in a black point. A line runs through the ring from the first end to the last. Fourth: three "
       "squares around a small gap. Two coloured lines cross in the lowest square, and they end at two edges that meet in a "
       "black point at the top.")


def mid(p, q, t=0.5):
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


def arrows(panel, p, q, n):
    for t in ((0.62,) if n == 1 else (0.55, 0.72)):
        panel.path([mid(p, q, 0.2), mid(p, q, t)], width=1.1, arrow="->")


def bow(p, q, h, n=16):
    """An arc from p to q with the height h on the left."""
    d = (q[0] - p[0], q[1] - p[1])
    return [(p[0] + d[0] * i / n - d[1] * h * math.sin(math.pi * i / n), p[1] + d[1] * i / n + d[0] * h *
             math.sin(math.pi * i / n)) for i in range(n + 1)]


@figure("g17-spcc-pathologies", size=(FULL, 1.65), panels=4, share=True, alt=ALT)
def pathologies(a, b, c, d):
    for panel in (a, b, c, d):
        panel.view(-1.3, 1.3, -1.4, 1.25)
    k = 0.85
    box = [(-k, -k), (k, -k), (k, k), (-k, k)]
    grey = tint("muted", 0.88)
    for panel in (a, b):
        panel.path(box, width=1.1, closed=True, fill=grey)
    for i, n in ((0, 1), (1, 1), (2, 2), (3, 2)):
        arrows(a, box[i], box[(i + 1) % 4], n)
    a.path([(0, -k), (0, k)], color="series1", width=1.8)
    a.path([(-k, 0), (k, 0)], color="series1", width=1.8)
    arrows(b, box[1], box[2], 1)
    arrows(b, box[3], box[0], 1)
    b.path([(-k, 0), (k, 0)], color="series1", width=1.8)
    # the strip: the squares P Q X W, Q R Y X, R P Z Y
    p, q, r = (0, -0.42), (-0.4, 0.27), (0.4, 0.27)
    w, x, y, z = (-0.55, -1.2), (-1.1, 0.95), (1.1, 0.95), (0.55, -1.2)
    for s in ((p, q, x, w), (q, r, y, x), (r, p, z, y)):
        c.path(list(s), width=1.1, closed=True, fill=grey)
    c.path([mid(p, w), mid(q, x), mid(r, y), mid(p, z)], color="series1", width=1.8)
    for e in ((p, w), (q, x), (r, y), (p, z)):
        c.path([mid(*e, 0.55), mid(*e, 0.88)], width=1.1, arrow="->")
    c.point(p, r=3)
    # three squares: A L O N, L B R O, O R D N, with two arcs between O and N
    o, n, left, low, right = (0, -0.05), (0, 0.95), (-0.65, -0.68), (0, -1.3), (0.65, -0.68)
    ends = (-1.2, 0.25), (1.2, 0.25)
    one, two = bow(o, n, 0.16), bow(o, n, -0.16)
    d.path([ends[0], left, *one], width=1.1, closed=True, fill=grey)
    d.path([ends[1], right, *two], width=1.1, closed=True, fill=grey)
    d.path([left, low, right, o], width=1.1, closed=True, fill=grey)
    d.path([mid(ends[0], n), (-0.52, 0.12), mid(left, o), mid(low, right)], color="series1", width=1.8)
    d.path([mid(ends[1], n), (0.52, 0.12), mid(right, o), mid(low, left)], color="series2", width=1.8)
    d.point(n, r=3)
    for panel, letter in zip((a, b, c, d), "abcd"):
        panel.caption = f"({letter})"
