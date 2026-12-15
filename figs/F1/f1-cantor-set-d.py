"""F1, Chapter 10, fig:cantor-set-d. Cantor's set D = {x : x not in f(x)} for a function from A to P(A).

A = {a, b, c, d} with f(a) = {a, b}, f(b) = {c}, f(c) = {} and f(d) = A. The left column holds A, the right column
the values of f and, at the bottom, the set D. The method: the program computes D by its definition, checks that it
is {b, c} as in the caption, and that D differs from f(x) at the element x for each x, so no arrow ends at D.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import column, dots, link, oval  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A = ["a", "b", "c", "d"]
F = {"a": {"a", "b"}, "b": {"c"}, "c": set(), "d": set(A)}
D = {x for x in A if x not in F[x]}
assert D == {"b", "c"}
for x in A:
    assert (x in D) != (x in F[x])          # D and f(x) differ at x
    assert F[x] != D


def name(s):
    return r"\varnothing" if not s else r"\{" + ", ".join(sorted(s)) + r"\}"


ALT = ("An arrow diagram. On the left the elements a, b, c, d; b and c are in colour. On the right the sets "
       "{a, b}, {c}, the empty set and {a, b, c, d}, with arrows from a, b, c, d to them in this order. Below them, "
       "in colour, the set D = {b, c}, which no arrow reaches.")


@figure("f1-cantor-set-d", size=(3.4, 2.2), alt=ALT)
def diagram(c):
    pa = column(0.0, 4, 0.45)
    pb = column(1.75, 5, 0.45, y0=-0.225)
    oval(c, 0.0, [p[1] for p in pa], name="A")
    oval(c, 2.4, [p[1] for p in pb], name=r"\mathcal{P}(A)", rx=0.95)
    for p, x in zip(pa, A):
        col = "accent" if x in D else "ink"
        dots(c, [p], [x], side="left", color=col)
    for p, x in zip(pb, A):
        c.point(p, r=1.6)
        c.label(p, name(F[x]), pos="right", gap=3.2)
    c.point(pb[4], r=1.6, color="accent")
    c.label(pb[4], "D = " + name(D), pos="right", gap=3.2, color="accent")
    for p, q in zip(pa, pb):
        link(c, p, q)
