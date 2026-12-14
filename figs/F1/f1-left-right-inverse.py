"""F1, Chapter 5, fig:fun-left-right-inverse. A left inverse of an injection and a right inverse of a surjection.

(a) The injection f from {1, 2} to {a, b, c} (black) and a left inverse g (colour): g undoes f, so g(f(x)) = x, and g
sends the extra element c anywhere, here to 1. (b) The surjection f from {1, 2, 3} to {a, b} (black) and a right
inverse h (colour): h picks for each element one arrow that ends there, so f(h(y)) = y. The method: the program checks
g o f = id and f o h = id from the pairs.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import column, dots, link, oval  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

F1 = {1: "a", 2: "b"}
G1 = {"a": 1, "b": 2, "c": 1}
assert all(G1[F1[x]] == x for x in F1)
F2 = {1: "a", 2: "b", 3: "b"}
H2 = {"a": 1, "b": 3}
assert all(F2[H2[y]] == y for y in H2)

ALT = ("Two panels. (a) Left {1, 2}, right {a, b, c}; black arrows 1 to a and 2 to b; coloured arrows back from a to "
       "1, b to 2 and c to 1. (b) Left {1, 2, 3}, right {a, b}; black arrows 1 to a, 2 and 3 to b; coloured arrows "
       "back from a to 1 and from b to 3.")


def two_way(c, A, B, f, back, fname, bname):
    pa = dict(zip(A, column(0.0, len(A), 0.55)))
    pb = dict(zip(B, column(1.8, len(B), 0.55)))
    oval(c, 0.0, [p[1] for p in pa.values()], name="A")
    oval(c, 1.8, [p[1] for p in pb.values()], name="B")
    dots(c, list(pa.values()), [str(a) for a in A], side="left")
    dots(c, list(pb.values()), B, side="right")
    for x, y in f.items():
        link(c, pa[x], pb[y], bend=0.12)
    for y, x in back.items():
        link(c, pb[y], pa[x], color="accent", bend=0.12)
    top = max(max(p[1] for p in pa.values()), max(p[1] for p in pb.values()))
    c.label((0.9, top + 0.42), fname, pos="above")
    c.label((0.9, -top - 0.42), bname, pos="below", color="accent")


@figure("f1-left-right-inverse", size=(FULL, 1.9), panels=2, alt=ALT)
def left_right(a, b):
    two_way(a, [1, 2], ["a", "b", "c"], F1, G1, "f", "g")
    two_way(b, [1, 2, 3], ["a", "b"], F2, H2, "f", "h")
    a.caption = r"$g \circ f = \mathrm{id}_A$: a left inverse"
    b.caption = r"$f \circ h = \mathrm{id}_B$: a right inverse"
