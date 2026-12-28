"""F13, Chapter 7, fig:dial-types. Five types as trees, with their levels and an object of the chapter for each.
"""

from mhb.figlib import FULL, figure

N = "N"


def fn(a, b):
    return (a, b)


def level(t):
    return 0 if t == N else max(level(t[0]) + 1, level(t[1]))


def lefts(t):
    """The largest number of left branches on a way from the root to a leaf."""
    return 0 if t == N else max(1 + lefts(t[0]), lefts(t[1]))


def tex(t):
    if t == N:
        return r"\mathbb{N}"
    a = tex(t[0])
    return (a if t[0] == N else "(" + a + ")") + r" \to " + tex(t[1])


ONE = fn(N, N)
CASES = [(N, "a number", 0.75), (ONE, "a function $f$", 2.6), (fn(N, ONE), "the function ack", 5.1), (fn(ONE, N), "a bound $B$", 8.0),
         (fn(fn(ONE, N), N), "a realizer", 11.3)]
assert [level(t) for t, _, _ in CASES] == [0, 1, 1, 2, 3] == [lefts(t) for t, _, _ in CASES]

HI = 2.1
ALT = ("Five trees. The leaves are the type of numbers, and an inner node is an arrow with the type of the argument on the left and the type "
       "of the value on the right. The left branches are colored. Tree 1 is a leaf, level 0, below it: a number. Tree 2 is a node with two leaves, "
       "level 1, below it: a function f. Tree 3 has a second node on the right, level 1, below it: the Ackermann function. Tree 4 has "
       "a second node on the left, level 2, below it: a bound B. Tree 5 has two more nodes, one below the other on the left, level 3, "
       "below it: a realizer from an exercise.")


@figure("f13-dial-types", size=(FULL, HI), alt=ALT)
def types(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    dx, dy = 0.52, 0.85

    def draw(t, x, y):
        if t == N:
            c.label((x, y - 0.02), r"\mathbb{N}", pos="center", size="footnotesize")
            return
        for side, kid, col, w in ((-1, t[0], "accent", 1.5), (1, t[1], "ink", 0.7)):
            part = 0.72 if kid == N else 1.0
            c.segment((x, y), (x + side * dx * part, y - dy * part), color=col, width=w)
            draw(kid, x + side * dx, y - dy)
        c.point((x, y))

    for t, name, x in CASES:
        depth = lefts(t)
        draw(t, x + (depth - 1) * dx / 2 if depth > 1 else x, H - 0.3)
        c.label((x, 1.45), tex(t), pos="center", size="footnotesize")
        c.text((x, 0.95), "level %d" % level(t), size="footnotesize", color="accent")
        c.text((x, 0.45), name, size="footnotesize", color="muted")
