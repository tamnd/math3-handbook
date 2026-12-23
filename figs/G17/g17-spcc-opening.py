"""G17, Chapter 11, fig:spcc-opening.

The path with four vertices, the three squares of its complex with glued sides, and a scheme of the three tori. The
program checks that each side of a square occurs with its partner, and that two midlines cross in a square exactly if
the letters are neighbours in the graph.
"""

import math

from mhb.figlib import FULL, figure

LETTERS = "abcd"
EDGES = [("a", "b"), ("b", "c"), ("c", "d")]
COLOR = dict(zip(LETTERS, ("series1", "series2", "series3", "series4")))
STEP = 1.75                    # the distance of the left sides of two squares
H = 1.0                        # the half height of each window


def sides(k):
    """The sides of the square number k: (letter, start, end), as the word x y x^-1 y^-1 runs around it."""
    x, y = EDGES[k]
    u, v = k * STEP, -0.5
    return [(x, (u, v), (u + 1, v)), (y, (u + 1, v), (u + 1, v + 1)), (x, (u, v + 1), (u + 1, v + 1)),
            (y, (u, v), (u, v + 1))]


def middle(p, q, t=0.5):
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


CROSS = {frozenset(s[0] for s in sides(k)) for k in range(3)}
assert CROSS == {frozenset(e) for e in EDGES}
for number in range(3):
    s = sides(number)
    for i, j in ((0, 2), (1, 3)):
        assert s[i][0] == s[j][0]
        assert all(math.isclose(s[i][2][m] - s[i][1][m], s[j][2][m] - s[j][1][m]) for m in (0, 1))

ALT = ("Left: four points a, b, c, d in a row, joined by three edges. Middle: three squares with the sides a and b, b and "
       "c, c and d. Opposite sides have the same letter and arrows in the same direction. Two coloured lines cross in the "
       "middle of each square. Right: three tori in a row. The first two share a circle b, and the last two share a "
       "circle c.")


@figure("g17-spcc-opening", size=(FULL, 1.5), panels=3, share=True, ratios=(1.5, 5.3, 4.0), alt=ALT)
def opening(a, b, c):
    a.view(-0.75, 0.75, -H, H)
    where = {x: (0, 0.72 - 0.48 * i) for i, x in enumerate(LETTERS)}
    for x, y in EDGES:
        a.path([where[x], where[y]], width=1.1)
    for x in LETTERS:
        a.point(where[x], x, pos="right", r=2, lcolor=COLOR[x])
    b.view(-0.4, 4.9, -H, H)
    for k in range(3):
        s = sides(k)
        b.path([s[0][1], s[0][2], s[1][2], s[2][1]], width=1.1, closed=True)
        for i, (x, p, q) in enumerate(s):
            b.path([middle(p, q, 0.25), middle(p, q, 0.62)], width=1.1, arrow="->")
            b.label(middle(p, q), x, pos=("below", "right", "above", "left")[i], color=COLOR[x], size="footnotesize", gap=3)
        for i, j in ((0, 2), (1, 3)):
            b.path([middle(*s[i][1:]), middle(*s[j][1:])], color=COLOR[s[i][0]], width=1.6)
    c.view(-2.0, 2.0, -H, H)
    big, small, flat = 0.6, 0.2, 0.55
    for k in range(3):
        x = 2 * big * (k - 1)
        c.path([(x + (big + small) * math.cos(t), (flat * big + small) * math.sin(t))
                for t in (2 * math.pi * i / 80 for i in range(80))], width=0.9, closed=True)
        low = [math.radians(200 + 140 * i / 24) for i in range(25)]
        c.path([(x + 0.36 * math.cos(t), 0.09 + 0.2 * math.sin(t)) for t in low], width=0.9)
        up = [math.radians(35 + 110 * i / 24) for i in range(25)]
        c.path([(x + 0.33 * math.cos(t), -0.12 + 0.2 * math.sin(t)) for t in up], width=0.9)
    for x, name in ((-big, "b"), (big, "c")):
        c.path([(x + small * math.cos(t), small * math.sin(t)) for t in (2 * math.pi * i / 40 for i in range(40))],
               color=COLOR[name], width=1.8, closed=True)
        c.label((x, 0.42), name, pos="above", color=COLOR[name], size="footnotesize")
    a.caption = "(a)~the graph"
    b.caption = "(b)~three squares"
    c.caption = "(c)~three tori"
