"""G7, Chapter 12, fig:vspc-restriction. A regular function on the line, put together from two open sets.

U_1 is the line without the point a, and U_2 is the line without the point b. The curves are the graphs of f_1, f_2 and f,
which are given by one polynomial.
"""

from mhb.figlib import WIDE, figure

A, B, L = -1.0, 1.0, 2.2
f = lambda x: 1.75 + 0.3 * (x ** 3 / 3 - x)
assert min(f(-L + 2 * L * i / 100) for i in range(101)) > 0.5

ALT = ("Three graphs over a line. On the left the point a is missing on the line and on the graph of f_1, over the set U_1. In "
       "the middle the point b is missing, over the set U_2. On the right the graph of f over the union has no gap.")


@figure("g7-vspc-restriction", size=(WIDE, 1.45), panels=3, alt=ALT)
def restriction(*cs):
    for c, hole, name, letter, dom in zip(cs, (A, B, None), ("f_1", "f_2", "f"), ("a", "b", ""),
                                          ("U_1", "U_2", r"U_1 \cup U_2")):
        c.segment((-L, 0), (L, 0), color="ink", width=0.7)
        c.curve([(x, f(x)) for x in (-L + 2 * L * i / 120 for i in range(121))], color="accent")
        c.label((-L, f(-L)), name, pos="below", size="footnotesize")
        if hole is not None:
            c.segment((hole, 0), (hole, f(hole)), color="muted", width=0.5, dash="dashed")
            c.point((hole, 0), letter, pos="above right", color="ink", hollow=True, r=2.0, size="footnotesize")
            c.point((hole, f(hole)), color="accent", hollow=True, r=2.0)
        c.label((0, 0), dom, pos="below", size="footnotesize", gap=5)
