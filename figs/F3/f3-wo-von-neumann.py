"""F3, Chapter 3, fig:wo-von-neumann. The von Neumann ordinals 0 to 4 and omega, with the membership relation.

Each ordinal is the set of the ordinals before it. An arc from beta to alpha says that beta is an element of alpha.
So every ordinal on the line is joined to every ordinal on its left, and omega is joined to all the finite ones. The
program builds 0 to 4 as sets and checks that the arcs are exactly the membership relation.
"""

import math

from mhb.figlib import FULL, figure

ORD = [frozenset()]
for _ in range(4):
    ORD.append(ORD[-1] | {ORD[-1]})
EDGES = [(i, j) for j in range(5) for i in range(5) if ORD[i] in ORD[j]]
assert EDGES == [(i, j) for j in range(5) for i in range(j)]   # beta in alpha exactly when beta < alpha
assert all(len(ORD[n]) == n for n in range(5))

X = [0.0, 1.6, 3.2, 4.8, 6.4]
XW = 9.6

ALT = ("Five dots on a line, marked 0, 1, 2, 3 and 4, then a gap with three dots, then a dot marked omega. Arcs "
       "above the line join each dot to every dot on its left. Arcs below the line join omega to each of the five "
       "finite dots. A line under the picture reads: 0 is the empty set, 1 is the set of 0, 2 is the set of "
       "0 and 1, 3 is the set of 0, 1 and 2, and omega is the set of all the natural numbers.")


@figure("f3-wo-von-neumann", size=(FULL, 2.1), alt=ALT)
def von_neumann(c):
    def bow(a, b, h, n=40):
        return [(a + (b - a) * t / n, h * math.sin(math.pi * t / n)) for t in range(n + 1)]

    for i, j in EDGES:
        c.curve(bow(X[i], X[j], 0.3 + 0.13 * (X[j] - X[i])), color="muted", width=0.5, smooth=True)
    for i in range(5):
        c.curve(bow(X[i], XW, -(0.25 + 0.07 * (XW - X[i]))), color="accent", width=0.5, smooth=True)
    for i, x in enumerate(X):
        c.point((x, 0), r=1.9)
        c.label((x - 0.05, 0), str(i), pos="below left", size="small")
    for k in range(3):
        c.point((7.6 + 0.45 * k, 0), r=0.8)
    c.point((XW, 0), r=1.9, color="accent")
    c.label((XW + 0.05, 0), r"\omega", pos="right", color="accent")
    c.label((XW / 2, -1.25), r"0 = \emptyset,\quad 1 = \{0\},\quad 2 = \{0, 1\},\quad 3 = \{0, 1, 2\},\quad"
            r" \omega = \{0, 1, 2, \dots\}", pos="center", size="small")
