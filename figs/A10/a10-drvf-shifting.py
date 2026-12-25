"""A10, Chapter 4, fig:drvf-shifting. An exact sequence A -> Q^0 -> Q^1 -> Q^2 -> C cut into short exact sequences.

The images C^1 and C^2 lie between the terms Q^j. The row of derived functors at the bottom shows how each cut moves
the degree by one. The program checks that the sum of the degree and of the number of cuts stays the same.
"""

from mhb.figlib import FULL, figure

CUTS = [("A", 3), ("C^1", 2), ("C^2", 1)]
assert {k + deg for k, (_, deg) in enumerate(CUTS)} == {3}

ALT = ("A row A, Q0, Q1, Q2, C with arrows. Below and between the terms Q lie C1 and C2, with an arrow down from each "
       "Q to the next C and an arrow up from it to the next Q. At the bottom, under A, C1 and C2, there are the "
       "third, the second and the first derived functor, joined by signs for isomorphic groups.")

Q = [1.5, 3.2, 4.9]


@figure("a10-drvf-shifting", size=(FULL, 2.3), alt=ALT)
def shifting(c):
    y, z, b = 2.0, 1.05, 0.0
    mids = [0.0, (Q[0] + Q[1]) / 2, (Q[1] + Q[2]) / 2]
    c.label((0.0, y), "A", pos="center", color="accent")
    c.label((6.4, y), "C", pos="center")
    for j, x in enumerate(Q):
        c.label((x, y), f"Q^{j}", pos="center")
    xs = [0.0, *Q, 6.4]
    for k in range(4):
        c.arrow((xs[k] + 0.3, y), (xs[k + 1] - 0.3, y), color="ink", width=0.6)
    for k in (1, 2):
        m = mids[k]
        c.label((m, z), f"C^{k}", pos="center", color="accent")
        c.arrow((Q[k - 1] + 0.16, y - 0.24), (m - 0.24, z + 0.22), color="accent", width=0.6)
        c.arrow((m + 0.24, z + 0.22), (Q[k] - 0.16, y - 0.24), color="accent", width=0.6)
    for m, (name, deg) in zip(mids, CUTS):
        c.label((m, b), f"R^{deg}F({name})", pos="center", color="accent")
        c.segment((m, b + 0.25), (m, (y if name == "A" else z) - 0.25), color="muted", width=0.4, dash="dashed")
    for k in (0, 1):
        c.label(((mids[k] + mids[k + 1]) / 2, b), r"\cong", pos="center")
