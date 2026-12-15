"""F1, Chapter 10, fig:pigeonhole. A function from a set of five elements to a set of four.

The method: the program checks that the pairs form a function from {1, ..., 5} to {a, b, c, d}, finds the pairs of
elements with the same value (by the pigeonhole principle there is at least one), and draws those two arrows in the
accent.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import column, dots, is_function, link, oval  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A = [1, 2, 3, 4, 5]
B = ["a", "b", "c", "d"]
PAIRS = [(1, "a"), (2, "c"), (3, "d"), (4, "b"), (5, "c")]
assert is_function(A, B, PAIRS)
f = dict(PAIRS)
same = [(x, y) for x in A for y in A if x < y and f[x] == f[y]]
assert same == [(2, 5)]                     # the one collision, named in the caption
hot = {x for pair in same for x in pair}

ALT = ("An arrow diagram from the set {1, 2, 3, 4, 5} to the set {a, b, c, d}. The arrows 1 to a, 3 to d and 4 to b "
       "are black; the arrows from 2 and from 5 both end at c and are drawn in colour.")


@figure("f1-pigeonhole", size=(2.4, 1.9), alt=ALT)
def diagram(c):
    pa = dict(zip(A, column(0.0, len(A), 0.42)))
    pb = dict(zip(B, column(1.6, len(B), 0.42)))
    oval(c, 0.0, [p[1] for p in pa.values()], name="A")
    oval(c, 1.6, [p[1] for p in pb.values()], name="B")
    dots(c, list(pa.values()), [str(a) for a in A], side="left")
    dots(c, list(pb.values()), B, side="right")
    for a, b in PAIRS:
        link(c, pa[a], pb[b], color="accent" if a in hot else "ink")
