r"""G17, Chapter 6, fig:bsth-britton.

The tree of BS(2, 3) = < a, t | t a^2 t^-1 = a^3 >. A vertex gA has a unique name a^i1 t^e1 a^i2 t^e2 ... with
0 <= i < 3 before t and 0 <= i < 2 before t^-1 and without a pinch. The names come from the normal form of the text.
"""

import math

from mhb.figlib import figure

M, N = 2, 3


def normal(word):
    """The vertex wA for a list of letters ('a', k) and ('t', e)."""
    out, k = [], 0                          # the entries (i, e), and the exponent of a at the end
    for c, e in word:
        if c == "a":
            k += e
            continue
        n, m = (N, M) if e == 1 else (M, N)  # a^n t^e = t^e a^m
        i, q = k % n, k // n
        if i == 0 and out and out[-1][1] == -e:
            k = out.pop()[0] + q * m
        else:
            out.append((i, e))
            k = q * m
    return tuple(out)


def letters(name):
    return [x for i, e in name for x in (("a", i), ("t", e))]


def neighbours(name):
    """The ends of the 3 edges that start at the vertex and the starts of the 2 edges that end there."""
    w = letters(name)
    return [(1, normal(w + [("a", i), ("t", 1)])) for i in range(N)] + [(-1, normal(w + [("a", i), ("t", -1)])) for i in range(M)]


WORD = [("t", 1), ("a", 1), ("t", -1), ("a", 1), ("t", 1), ("a", -1), ("t", -1), ("a", -1)]
PATH = [normal(WORD[:k]) for k in range(len(WORD) + 1)]
PATH = [v for k, v in enumerate(PATH) if k == 0 or v != PATH[k - 1]]
assert len(PATH) == 5 and len(set(PATH)) == 5 and PATH[0] == ()
assert normal([("t", 1), ("a", 2), ("t", -1), ("a", -3)]) == ()

PLACE, EDGES = {PATH[2]: (0.0, 0.0)}, []
RADIUS = [1.0, 1.66, 1.98]
WIDE = 1.35                                 # the picture is stretched in the direction of x


def grow(v, came, middle, width, depth):
    """Place the neighbours of v in a sector with this middle and width (in degrees), so that no two edges cross."""
    ends = neighbours(v)
    assert len({n for _, n in ends}) == 5
    todo = [x for x in ends if x[1] != came]
    if came is None:                        # the path runs from left to right through the middle
        rest = iter([(90.0, 80.0), (240.0, 56.0), (300.0, 56.0)])
        slots = [{PATH[1]: (180.0, 64.0), PATH[3]: (0.0, 64.0)}.get(n) or next(rest) for _, n in todo]
    else:
        part = width / 4
        todo.sort(key=lambda x: x[1] not in PATH)
        if v == PATH[1]:                    # A and wA are the upper neighbours of their sectors
            todo.reverse()
        slots = [(middle + part * (1.5 - k), part) for k in range(4)]
    for (sign, n), (angle, share) in zip(todo, slots):
        t = math.radians(angle)
        PLACE[n] = (WIDE * RADIUS[depth] * math.cos(t), RADIUS[depth] * math.sin(t))
        EDGES.append((v, n, sign, depth))
        if depth < 2:
            grow(n, v, angle, share, depth + 1)


grow(PATH[2], None, 0.0, 360.0, 0)
assert len(PLACE) == 1 + 5 + 20 + 80
ALT = ("A tree with five edges at each vertex. Three of them have arrows away from the vertex, and two have arrows toward it. "
       "A thick path with four edges starts at the vertex A and ends at the vertex wA.")


@figure("g17-bsth-britton", size=(5.08, 3.3), alt=ALT)
def britton(c):
    heavy = {frozenset(p) for p in zip(PATH, PATH[1:])}
    for v, n, sign, depth in EDGES:
        p, q = PLACE[v], PLACE[n]
        if sign == -1:
            p, q = q, p
        on = frozenset((v, n)) in heavy
        color, width = ("accent", 2.0) if on else ("ink", [0.9, 0.7, 0.4][depth])
        if depth < 2:
            mid = (p[0] + 0.62 * (q[0] - p[0]), p[1] + 0.62 * (q[1] - p[1]))
            c.path([p, mid], color=color, width=width, arrow="->")
        c.path([p, q], color=color, width=width)
    for v, p in PLACE.items():
        near = min(sum(v in e[:2] for e in EDGES), 5)
        if near == 5:
            c.point(p, color="ink", r=1.8)
    c.label(PLACE[PATH[0]], "A", pos="above right", gap=3)
    c.label(PLACE[PATH[4]], "wA", pos="above left", gap=3)
    c.label(PLACE[PATH[1]], "tA", pos="above right", gap=4)
