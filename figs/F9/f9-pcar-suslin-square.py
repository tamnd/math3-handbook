"""F9, Chapter 7, fig:pcar-suslin-square. Pairs of successors in a tree, and the nodes next to a branch."""

from mhb.figlib import FULL, figure

T, T0, T1 = (2.0, 0.7), (1.2, 1.4), (2.8, 1.4)
U, U0, U1 = (0.9, 2.1), (0.4, 2.8), (1.4, 2.8)
EDGES = [((2.0, 0.0), T), (T, T0), (T, T1), (T0, U), (U, U0), (U, U1), (T0, (1.7, 2.1)), (T1, (2.5, 2.1)), (T1, (3.1, 2.1))]
assert all(q[1] > p[1] for p, q in EDGES)
PATH = [(1.6, 0.0), (1.9, 0.7), (1.6, 1.4), (2.0, 2.1), (1.8, 2.8)]
OFF = [(0.8, 0.7), (2.8, 1.4), (0.8, 2.1), (2.8, 2.8)]      # the successor off the branch at each node
assert all(PATH[k][1] < OFF[k][1] == PATH[k + 1][1] for k in range(4))

ALT = ("Two panels with trees that grow upward. Left: above the root stands a node t with the successors t_0 on the "
       "left and t_1 on the right. The node u is above t_0, and it has the successors u_0 and u_1. The nodes t_1 and "
       "u_1 are ringed, and they are in different parts of the tree. Right: a thick path goes up from the root. At "
       "each of its first four nodes a thin line leads to one ringed node that is not on the path.")


@figure("f9-pcar-suslin-square", size=(FULL * 0.9, 2.2), panels=2, alt=ALT)
def suslin_square(a, b):
    for p, q in EDGES:
        a.segment(p, q, color="muted", width=0.7)
    for p in {p for e in EDGES for p in e}:
        a.point(p, r=1.6, color="muted")
    for p, s, pos in ((T, "t", "below right"), (T0, "t_0", "left"), (T1, "t_1", "right"), (U, "u", "left"),
                      (U0, "u_0", "above"), (U1, "u_1", "above")):
        a.point(p, r=2.1)
        a.label(p, s, pos=pos, size="footnotesize", gap=7 if s in ("t_1", "u_1") else 4)
    for p in (T1, U1):
        a.circle(p, 0.15, color="accent", width=1.0)
    b.polyline([*PATH, (1.9, 3.2)], color="accent", width=2.0)
    for p, q in zip(PATH, OFF):
        b.segment(p, q, color="muted", width=0.7)
        b.point(q, r=2.1)
        b.circle(q, 0.15, color="accent", width=1.0)
    for p in PATH:
        b.point(p, r=2.1)
    b.label((1.9, 3.2), "G", pos="above", size="footnotesize", color="accent", gap=3)
    a.point((2.0, 3.5), r=0.1, color="white")
    a.caption = "two pairs"
    b.caption = "a branch and an antichain"
