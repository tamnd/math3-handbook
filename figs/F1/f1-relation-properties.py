"""F1, Chapter 6, fig:relation-properties. One small directed graph for each of the four properties of a relation.

Each panel shows a relation on {1, 2, 3} that has the property, and the part of the picture that the property is about
is in the accent. (a) reflexive: a loop at each dot. (b) symmetric: each arrow has an arrow back. (c) antisymmetric:
no two different dots have arrows both ways. (d) transitive: the two steps 1 to 2 to 3 have the shortcut 1 to 3. The
method: the program tests each relation against the definition of its property.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import dots, link, loop_arrow  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

X = [1, 2, 3]
RELS = [
    {(1, 1), (2, 2), (3, 3), (1, 2)},
    {(1, 2), (2, 1), (2, 3), (3, 2)},
    {(1, 2), (2, 3), (3, 1), (2, 2)},
    {(1, 2), (2, 3), (1, 3)},
]


def reflexive(R):
    return all((a, a) in R for a in X)


def symmetric(R):
    return all((b, a) in R for a, b in R)


def antisymmetric(R):
    return all(a == b for a, b in R if (b, a) in R)


def transitive(R):
    return all((a, d) in R for a, b in R for c, d in R if b == c)


TESTS = [reflexive, symmetric, antisymmetric, transitive]
for R, t in zip(RELS, TESTS):
    assert t(R)

POS = {1: (0.0, 0.0), 2: (0.6, 1.0), 3: (1.2, 0.0)}
SIDE = {1: "below", 2: "right", 3: "below"}
OUT = {1: 180, 2: 90, 3: 0}

ALT = ("Four small graphs on the dots 1, 2, 3. (a) A loop at each dot, in colour, and an arrow from 1 to 2. (b) Arrows "
       "both ways between 1 and 2 and between 2 and 3. (c) Arrows 1 to 2, 2 to 3, 3 to 1 and a loop at 2, with no "
       "pair of arrows both ways. (d) Arrows 1 to 2 and 2 to 3, and the shortcut 1 to 3 in colour.")


def draw(c, R, accent):
    for a, b in sorted(R):
        col = "accent" if (a, b) in accent else "ink"
        if a == b:
            loop_arrow(c, POS[a], toward=OUT[a], color=col)
        else:
            both = (b, a) in R
            link(c, POS[a], POS[b], color=col, bend=0.14 if both else 0.0, shrink=0.1)
    for a in X:
        dots(c, [POS[a]], [str(a)], side=SIDE[a])


@figure("f1-relation-properties", size=(FULL, 1.6), panels=4, alt=ALT)
def properties(a, b, c, d):
    draw(a, RELS[0], {(1, 1), (2, 2), (3, 3)})
    draw(b, RELS[1], RELS[1])
    draw(c, RELS[2], set())
    draw(d, RELS[3], {(1, 3)})
    a.caption = "reflexive"
    b.caption = "symmetric"
    c.caption = "antisymmetric"
    d.caption = "transitive"
