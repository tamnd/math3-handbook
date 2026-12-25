"""P5, Chapter 1, fig:entr-questions. A tree of questions for a race with eight horses.

The favourite, the horses 2, 3 and 4, and four outsiders have the chances 1/2, 1/4, 1/8, 1/16 and 1/64 (four times). A
round node is a question and a box is a horse. The column of a box is the number of questions. The program checks that
the leaves have the depth log(1/p), that both answers of each question are equally likely, and that the mean is 2.
"""

from fractions import Fraction as F
from math import log2

from mhb.figlib import FULL, figure, tint

LEAVES = [(1, -1.0, 2), (2, -1.0, 4), (3, -1.0, 8), (4, -1.0, 16),
          (6, 1.05, 64), (6, 0.35, 64), (6, -0.35, 64), (6, -1.05, 64)]
NODES = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0.7), (5, -0.7)]
EDGES = [((k, 0), (k + 1, 0)) for k in range(4)] + [((k, 0), (k + 1, -1.0)) for k in range(4)]
EDGES += [((4, 0), (5, s * 0.7)) for s in (1, -1)]
EDGES += [((5, s * 0.7), (6, round(s * 0.7 + t, 2))) for s in (1, -1) for t in (0.35, -0.35)]
assert sum(F(1, n) for _, _, n in LEAVES) == 1
assert all(log2(n) == depth for depth, _, n in LEAVES)
assert sum(F(depth, n) for depth, _, n in LEAVES) == 2
assert len(EDGES) == len(NODES) + len(LEAVES) - 1   # a tree


def below(p):
    """The total chance of the horses below the point p of the tree."""
    kids = [q for a, q in EDGES if a == p]
    return sum(map(below, kids)) if kids else F(1, {(d, y): n for d, y, n in LEAVES}[p])


for node in NODES:
    a, b = (below(q) for p, q in EDGES if p == node)
    assert a == b

ALT = ("A tree that grows from left to right. Four round nodes in a row each have a branch down to a box, with the "
       "chances 1/2, 1/4, 1/8 and 1/16 after 1, 2, 3 and 4 questions. A fifth node splits two more times into four "
       "boxes with the chance 1/64 after 6 questions.")


@figure("p5-entr-questions", size=(FULL, 2.3), alt=ALT)
def questions(c):
    for p, q in EDGES:
        c.segment(p, q, color="ink", width=0.8)
    for p in NODES:
        c.circle(p, 0.13, fill="white", color="accent", width=1.2)
    for depth, y, n in LEAVES:
        c.rounded_rect(depth - 0.24, y - 0.26, depth + 0.24, y + 0.26, 0.05, fill=tint("accent"), color="accent")
        c.label((depth, y), rf"\tfrac1{{{n}}}", pos="center")
    c.text((0.42, -0.72), "yes", size="footnotesize")
    c.text((0.5, 0.17), "no", size="footnotesize")
    c.segment((0.5, -1.55), (6.3, -1.55), color="light", width=0.5)
    c.text((-0.2, -1.8), "questions", pos="right", size="footnotesize", gap=0)
    for k in range(1, 7):
        c.label((k, -1.8), str(k), pos="center", size="footnotesize")
