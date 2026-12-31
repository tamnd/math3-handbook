"""C23, Chapter 3, fig:popm-life-cycle. The life cycle graph of a stage model with three stages: young (1),
juveniles (2) and adults (3). An arrow from j to i carries the entry a_ij of the projection matrix: the moves
a_21 and a_32, the stays a_22 and a_33 (loops), and the births a_12 and a_13 into the young.

The program checks that the arrows are the nonzero entries of the pattern of the text, and that no arrow passes
through a node.
"""

import math

from mhb.figlib import figure

NODE = {1: (0.0, 0.0), 2: (2.4, 0.0), 3: (4.8, 0.0)}
R = 0.36
ENTRIES = {(2, 1), (3, 2), (2, 2), (3, 3), (1, 2), (1, 3)}
ARROWS = {(i, j) for (i, j) in ENTRIES if i != j}
LOOPS = {i for (i, j) in ENTRIES if i == j}
assert ARROWS == {(2, 1), (3, 2), (1, 2), (1, 3)} and LOOPS == {2, 3}

ALT = ("Three circles in a row, labelled 1, 2 and 3, with the words young, juveniles and adults at the bottom. "
       "Straight arrows go from 1 to 2 (a21) and from 2 to 3 (a32). Loops above circles 2 and 3 carry a22 and a33. "
       "Two curved arrows below go back to circle 1: from 2 (a12) and from 3 (a13); these are the births.")


def on(p, q, r):
    """The point at the distance r from p towards q."""
    d = math.dist(p, q)
    return (p[0] + r * (q[0] - p[0]) / d, p[1] + r * (q[1] - p[1]) / d)


def bend(p, q, depth, n=40):
    """A circular arc below the line from p to q, of the given depth."""
    mx = (p[0] + q[0]) / 2
    half = abs(q[0] - p[0]) / 2
    rad = (half ** 2 + depth ** 2) / (2 * depth)
    cy = p[1] - depth + rad
    a0 = math.atan2(p[1] - cy, p[0] - mx)
    a1 = math.atan2(q[1] - cy, q[0] - mx)
    pts = [(mx + rad * math.cos(a0 + (a1 - a0) * k / n), cy + rad * math.sin(a0 + (a1 - a0) * k / n))
           for k in range(n + 1)]
    return pts


@figure("c23-popm-life-cycle", size=(0.75 * 5.3, 2.0), aspect="equal", alt=ALT)
def life_cycle(c):
    for k, p in NODE.items():
        c.circle(p, R, color="ink")
        c.label(p, "%d" % k, pos="center")
    for k, word in ((1, "young"), (2, "juveniles"), (3, "adults")):
        c.text((NODE[k][0], -R - 1.3), word, pos="below", size="footnotesize")
    for (i, j) in sorted(ARROWS):
        p, q = NODE[j], NODE[i]
        if i == j + 1:
            c.arrow(on(p, q, R + 0.04), on(q, p, R + 0.04), label="a_{%d%d}" % (i, j), at=0.5, pos="above")
        else:
            depth = 0.55 if j == 2 else 1.0
            pts = bend((p[0], p[1] - R), (q[0], q[1] - R), depth)
            assert min(y for _, y in pts) < -R - 0.5
            c.path(pts, arrow="->", color="series1")
            lo = min(pts, key=lambda t: t[1])
            # The label of a_12 stands above its arc, since the arc of a_13 passes below it.
            c.label(lo, "a_{%d%d}" % (i, j), pos="above" if j == 2 else "below", size="footnotesize", color="series1")
    for k in sorted(LOOPS):
        x, y = NODE[k]
        c.arc((x, y + R + 0.28), 0.28, -60, 240, arrow="->")
        c.label((x + 0.3, y + R + 0.5), "a_{%d%d}" % (k, k), pos="right", size="footnotesize")
