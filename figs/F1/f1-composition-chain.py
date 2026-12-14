"""F1, Chapter 5, fig:fun-composition-chain. The composite g o f: first f from A to B, then g from B to C.

(a) The two steps, f from A to B and g from B to C. (b) The composite g o f from A to C: each arrow ends where the path
of two steps in (a) ends. The method: the program computes g(f(a)) for each a from the two lists of pairs, and draws
the arrow of a to that element of C.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import column, dots, is_function, link, mapping, oval  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A = [1, 2, 3]
B = ["p", "q", "r", "s"]
C = ["x", "y"]
F = {1: "p", 2: "r", 3: "r"}
G = {"p": "y", "q": "x", "r": "x", "s": "y"}
assert is_function(A, B, list(F.items())) and is_function(B, C, list(G.items()))
GF = {a: G[F[a]] for a in A}
assert GF == {1: "y", 2: "x", 3: "x"}

ALT = ("Two panels. (a) Three ovals A = {1, 2, 3}, B = {p, q, r, s} and C = {x, y} from left to right. Arrows f go "
       "from 1 to p and from 2 and 3 to r; arrows g go from p and s to y and from q and r to x. (b) The ovals A and C "
       "only, with coloured arrows g o f from 1 to y and from 2 and 3 to x.")

GAP = 0.5


@figure("f1-composition-chain", size=(FULL, 2.2), panels=2, alt=ALT)
def chain(a, b):
    pa = dict(zip(A, column(0.0, len(A), GAP)))
    pb = dict(zip(B, column(1.7, len(B), GAP)))
    pc = dict(zip(C, column(3.4, len(C), GAP)))
    for x, ps, nm in ((0.0, pa, "A"), (1.7, pb, "B"), (3.4, pc, "C")):
        oval(a, x, [p[1] for p in ps.values()], name=nm)
    dots(a, list(pa.values()), [str(v) for v in A], side="left")
    dots(a, list(pb.values()), B, side="above")
    dots(a, list(pc.values()), C, side="right")
    for u, v in F.items():
        link(a, pa[u], pb[v])
    for u, v in G.items():
        link(a, pb[u], pc[v])
    a.label((0.85, 1.05), "f", pos="above")
    a.label((2.55, 1.05), "g", pos="above")
    mapping(b, A, C, list(GF.items()), xb=1.7, gap=GAP, names=("A", "C"), color="accent")
    b.label((0.85, 1.05), r"g \circ f", pos="above", color="accent")
    a.caption = "first $f$, then $g$"
    b.caption = r"the composite $g \circ f$"
