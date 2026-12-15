"""D1, Chapter 1, fig:sum-rule. The sum rule for two disjoint sets A and B with 4 and 3 elements.

Panel (a) draws A and B as two ovals with no common point, inside a dashed frame for the union. Panel (b) numbers the
same dots: 1 to 4 in A, then 5 to 7 in B, so that the numbering of B is its own count shifted by 4. The method: the
program builds the bijection from [7] to the union as the count of A followed by the count of B shifted by |A|, and
checks that it is one to one and onto, and that A and B are disjoint.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import dots, oval  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

# the dots of A in a 2 by 2 block, the dots of B in a column
A = [(0.0, 0.25), (0.45, 0.25), (0.0, -0.25), (0.45, -0.25)]
B = [(1.55, 0.4), (1.55, 0.0), (1.55, -0.4)]
assert not set(A) & set(B)
COUNT = {k + 1: p for k, p in enumerate(A)} | {len(A) + k + 1: p for k, p in enumerate(B)}
assert sorted(COUNT) == list(range(1, len(A) + len(B) + 1))
assert len(set(COUNT.values())) == len(A) + len(B) == 7

ALT = ("Two panels. (a) An oval A with four dots and an oval B with three dots, apart from each other, inside a "
       "dashed rounded frame labelled A union B. (b) The same picture with the dots of A numbered 1, 2, 3, 4 and the "
       "dots of B numbered 5, 6, 7 in the accent colour.")


def sets(c):
    oval(c, 0.225, 0.0, 0.55, 0.55, name="A")
    oval(c, 1.55, 0.0, 0.32, 0.65, name="B")
    c.rounded_rect(-0.5, -0.82, 2.05, 0.98, 0.18, color="muted", dash="dashed")
    c.label((2.05, -0.82), r"A \cup B", pos="below left")


@figure("d1-sum-rule", size=(FULL, 1.9), panels=2, alt=ALT)
def sum_rule(a, b):
    sets(a)
    dots(a, A, [""] * len(A))
    dots(a, B, [""] * len(B))
    a.caption = r"$\lvert A \rvert = 4$, $\lvert B \rvert = 3$"
    sets(b)
    for k, p in COUNT.items():
        in_b = k > len(A)
        dots(b, [p], [str(k)], side="right" if in_b else ("left" if p[0] == 0.0 else "right"),
             color="accent" if in_b else "ink")
    b.caption = r"$\lvert A \cup B \rvert = 4 + 3$"
