"""D7, Chapter 10, fig:flga-averaging. The path with two edges, its three possible roots, and the factor 2/3."""

from mhb.figlib import FULL, figure

from flagkit import graph, isomorphic

POS = {0: (0.0, 0.0), 1: (0.6, 0.9), 2: (1.2, 0.0)}
PATH = [(0, 1), (1, 2)]


def swap(e, r):
    """The edges after the vertices 0 and r change their names."""
    m = {0: r, r: 0}
    return [(m.get(a, a), m.get(b, b)) for a, b in e]


GOOD = [isomorphic(3, PATH, swap(PATH, r), 1) for r in range(3)]
assert GOOD == [True, False, True]
ALT = ("Left: the flag alpha 4, a path with two edges whose left end is a square root. An arrow leads to two thirds times the "
       "path with no root. Right of a vertical line: the path three times, with the root at the left end, in the middle, and "
       "at the right end. The names below are alpha 4, alpha 3 and alpha 4.")


@figure("d7-flga-averaging", size=(FULL, 1.25), aspect="equal", alt=ALT)
def averaging(c):
    graph(c, (0, 0), POS, PATH, roots=(0,))
    c.label((0.6, -0.5), r"\alpha_4", pos="center")
    c.arrow((1.6, 0.4), (2.5, 0.4), color="accent", width=1.1)
    c.label((2.95, 0.4), r"\tfrac23", pos="center", color="accent")
    graph(c, (3.3, 0), POS, PATH)
    c.segment((5.2, -0.7), (5.2, 1.1), color="muted", width=0.6)
    for r in range(3):
        graph(c, (5.9 + 1.9 * r, 0), POS, PATH, roots=(r,))
        c.label((6.5 + 1.9 * r, -0.5), r"\alpha_4" if GOOD[r] else r"\alpha_3", pos="center",
                color="accent" if GOOD[r] else "ink")
