"""C7, Chapter 10, fig:lpro-jobs. The graph of the split jobs and a matching.

The program checks that the solution has the loads 9 and 9, that only the jobs 2 and 4 are split, that the plan has the
loads 12 and 7, and that no plan has a makespan below 12."""

from fractions import Fraction as Q
from itertools import product

from mhb.figlib import FULL, figure

TIME = {1: [4, 6, 2, 6], 2: [7, 7, 7, 5]}
X = {(1, 1): Q(1), (1, 3): Q(1), (1, 2): Q(1, 4), (2, 2): Q(3, 4), (1, 4): Q(1, 4), (2, 4): Q(3, 4)}
assert all(sum(x for (i, j), x in X.items() if j == k) == 1 for k in range(1, 5))
assert all(sum(TIME[i][j - 1] * x for (i, j), x in X.items() if i == m) == 9 for m in (1, 2))
load = lambda plan: [sum(TIME[i][j] for j in range(4) if plan[j] == i) for i in (1, 2)]
PLAN = (1, 2, 1, 1)
assert load(PLAN) == [12, 7] and min(max(load(p)) for p in product((1, 2), repeat=4)) == 12

M = {1: (0, 0), 2: (4.4, 0)}
J = {1: (-2.0, 1.1), 3: (-2.0, -1.1), 2: (2.2, 1.3), 4: (2.2, -1.3)}
R = 0.36

ALT = ("Two copies of a graph with the machines 1 and 2 as squares and the jobs 1 to 4 as circles. The jobs 1 and 3 are joined "
       "to the machine 1. The jobs 2 and 4 are joined to both machines, and these four edges form a cycle. (a) The edges "
       "of the jobs 1 and 3 have the number 1, the edges from the jobs 2 and 4 to the machine 1 have 1/4, and those to "
       "the machine 2 have 3/4. (b) The edges from the job 2 to the machine 2 and from the job 4 to the machine 1 are "
       "thick, the edges of the jobs 1 and 3 are thin, and the other two edges are dotted.")


def nodes(c):
    for i, (x, y) in M.items():
        c.polygon([(x - R, y - R), (x + R, y - R), (x + R, y + R), (x - R, y + R)], fill="white", width=0.9)
        c.label((x, y), str(i), pos="center")
    for j, p in J.items():
        c.circle(p, R, color="ink", width=0.9, fill="white")
        c.label(p, str(j), pos="center")


@figure("c7-lpro-jobs", size=(FULL, 1.75), panels=2, alt=ALT)
def jobs(a, b):
    for (i, j), x in X.items():
        p, q = J[j], M[i]
        a.segment(p, q, color="ink", width=0.8)
        up = "above" if j in (1, 2) else "below"
        side = " right" if j in (1, 3) or i == 2 else " left"
        a.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(x), pos=up + side, gap=2.5, size="footnotesize")
        if j in (1, 3):
            b.segment(p, q, color="ink", width=0.8)
        elif PLAN[j - 1] == i:
            b.segment(p, q, color="accent", width=2.4)
        else:
            b.segment(p, q, color="muted", width=0.9, dash="dotted")
    nodes(a)
    nodes(b)
    a.caption = "the corner for T = 9"
    b.caption = "a plan with the loads 12 and 7"
