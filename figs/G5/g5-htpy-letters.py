"""G5, Chapter 1, fig:htpy-letters. The 26 capital letters sorted into three homotopy types.

Each letter is a union of polylines and arcs in a box of width about 0.6 and height 1, drawn so that the strokes
meet only at vertices of the polylines. The program turns each letter into a graph and removes the arms one after
another, as in ex:htpy-letters: it removes a vertex of degree 1 with its edge until none is left. What stays is the
core of the letter, drawn over it in the accent colour: a point for a tree, a loop or two loops otherwise. The
program checks that the cores give 19 points, 6 loops and 1 figure eight, that B is the only letter with two loops,
and that the letters with a loop are A, D, O, P, Q and R, as the example says. The count of loops is the first
Betti number E - V + 1 of the connected graph.
"""

import math

from mhb.figlib import FULL, figure


def arc(cx, cy, rx, ry, a0, a1, step=7.5):
    n = max(2, round(abs(a1 - a0) / step) + 1)
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / (n - 1))),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / (n - 1)))) for k in range(n)]


T3 = 1 / 3
LETTERS = {
    "A": [[(0, 0), (0.1, T3), (0.3, 1), (0.5, T3), (0.6, 0)], [(0.1, T3), (0.5, T3)]],
    "B": [[(0, 0), (0, 0.5), (0, 1)], [(0, 1)] + arc(0.3, 0.75, 0.25, 0.25, 90, -90) + [(0, 0.5)],
          [(0.3, 0.5)] + arc(0.32, 0.25, 0.25, 0.25, 90, -90) + [(0, 0)]],
    "C": [arc(0.32, 0.5, 0.32, 0.5, 45, 315)],
    "D": [[(0, 0), (0, 1)], [(0, 1)] + arc(0.2, 0.5, 0.4, 0.5, 90, -90) + [(0, 0)]],
    "E": [[(0, 0), (0, 0.5), (0, 1)], [(0, 1), (0.55, 1)], [(0, 0.5), (0.45, 0.5)], [(0, 0), (0.55, 0)]],
    "F": [[(0, 0), (0, 0.5), (0, 1)], [(0, 1), (0.55, 1)], [(0, 0.5), (0.45, 0.5)]],
    "G": [arc(0.32, 0.5, 0.32, 0.5, 45, 360), [(0.64, 0.5), (0.36, 0.5)]],
    "H": [[(0, 0), (0, 0.5), (0, 1)], [(0.6, 0), (0.6, 0.5), (0.6, 1)], [(0, 0.5), (0.6, 0.5)]],
    "I": [[(0.15, 0), (0.15, 1)]],
    "J": [[(0.45, 1)] + arc(0.225, 0.25, 0.225, 0.25, 0, -180)],
    "K": [[(0, 0), (0, 0.45), (0, 1)], [(0, 0.45), (0.55, 1)], [(0, 0.45), (0.55, 0)]],
    "L": [[(0, 1), (0, 0), (0.5, 0)]],
    "M": [[(0, 0), (0, 1), (0.35, 0.4), (0.7, 1), (0.7, 0)]],
    "N": [[(0, 0), (0, 1), (0.6, 0), (0.6, 1)]],
    "O": [arc(0.32, 0.5, 0.32, 0.5, 0, 360)],
    "P": [[(0, 0), (0, 0.5), (0, 1)], [(0, 1)] + arc(0.3, 0.75, 0.25, 0.25, 90, -90) + [(0, 0.5)]],
    "Q": [arc(0.32, 0.5, 0.32, 0.5, 0, 360), [(0.32 + 0.32 * math.cos(math.radians(315)),
                                             0.5 + 0.5 * math.sin(math.radians(315))), (0.68, -0.05)]],
    "R": [[(0, 0), (0, 0.5), (0, 1)], [(0, 1)] + arc(0.3, 0.75, 0.25, 0.25, 90, -90) + [(0, 0.5)],
          [(0.3, 0.5), (0.6, 0)]],
    "S": [arc(0.3, 0.75, 0.28, 0.25, 30, 270) + arc(0.3, 0.25, 0.28, 0.25, 90, -150)[1:]],
    "T": [[(0, 1), (0.3, 1), (0.6, 1)], [(0.3, 1), (0.3, 0)]],
    "U": [[(0, 1)] + arc(0.3, 0.3, 0.3, 0.3, 180, 360) + [(0.6, 1)]],
    "V": [[(0, 1), (0.3, 0), (0.6, 1)]],
    "W": [[(0, 1), (0.18, 0), (0.36, 0.7), (0.54, 0), (0.72, 1)]],
    "X": [[(0, 0), (0.3, 0.5), (0.6, 1)], [(0, 1), (0.3, 0.5), (0.6, 0)]],
    "Y": [[(0, 1), (0.3, 0.5), (0.6, 1)], [(0.3, 0.5), (0.3, 0)]],
    "Z": [[(0, 1), (0.6, 1), (0, 0), (0.6, 0)]],
}
assert sorted(LETTERS) == [chr(ord("A") + k) for k in range(26)]


def snap(p):
    return (round(p[0], 3) + 0.0, round(p[1], 3) + 0.0)


def graph(strokes):
    edges = set()
    for s in strokes:
        for p, q in zip(s, s[1:]):
            p, q = snap(p), snap(q)
            if p != q:
                edges.add(frozenset((p, q)))
    return edges


def core(edges):
    """Remove arms: a vertex of degree 1 and its edge, until there is none. Give back the edges left and, for a
    tree, the last vertex."""
    edges = set(edges)
    last = None
    while True:
        deg = {}
        for e in edges:
            for v in e:
                deg[v] = deg.get(v, 0) + 1
        leaves = [v for v, d in deg.items() if d == 1]
        if not leaves:
            return edges, last
        v = min(leaves)
        e = next(e for e in edges if v in e)
        edges.discard(e)
        last = next(iter(e - {v}))


CORES, LOOPS = {}, {}
for L, strokes in LETTERS.items():
    E = graph(strokes)
    V = {v for e in E for v in e}
    LOOPS[L] = len(E) - len(V) + 1
    CORES[L] = core(E)
    assert (len(CORES[L][0]) == 0) == (LOOPS[L] == 0)
TREES = [L for L in LETTERS if LOOPS[L] == 0]
ONE = [L for L in LETTERS if LOOPS[L] == 1]
TWO = [L for L in LETTERS if LOOPS[L] == 2]
assert len(TREES) == 19 and ONE == list("ADOPQR") and TWO == ["B"], (TREES, ONE, TWO)

ALT = ("The capital letters drawn in grey, in two rows. The top row has the 19 letters C, E, F, G, H, I, J, K, L, M, "
       "N, S, T, U, V, W, X, Y and Z, each with a coloured dot on it. The bottom row has A, D, O, P, Q and R, each "
       "with its loop drawn in colour, and then B with both of its loops in colour.")

STEP = 1.08


def draw(c, L, x0, y0):
    for s in LETTERS[L]:
        c.path([(x0 + x, y0 + y) for x, y in s], color="light", width=2.2)
    edges, last = CORES[L]
    if edges:
        for e in edges:
            p, q = tuple(e)
            c.path([(x0 + p[0], y0 + p[1]), (x0 + q[0], y0 + q[1])], color="accent", width=1.0)
    else:
        c.point((x0 + last[0], y0 + last[1]), color="accent", r=1.8)


@figure("g5-htpy-letters", size=(FULL, 1.6), alt=ALT)
def plot(c):
    for k, L in enumerate(TREES):
        draw(c, L, k * STEP, 1.9)
    c.text((-0.3, 2.4), "point", pos="left", size="footnotesize")
    for k, L in enumerate(ONE):
        draw(c, L, k * STEP, 0)
    c.text((-0.3, 0.5), "circle", pos="left", size="footnotesize")
    draw(c, "B", 8 * STEP, 0)
    c.text((8 * STEP + 0.6, 0.5), r"$S^1 \vee S^1$", pos="right", size="footnotesize")
