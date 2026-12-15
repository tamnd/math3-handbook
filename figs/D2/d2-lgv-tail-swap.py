"""D2, Chapter 2, fig:lgv-tail-swap. Two paths that meet, before and after the tail swap.

The paths go from A1 = (0, 1) and A2 = (1, 0) to B1 = (3, 4) and B2 = (4, 3). P1 is N E E N E N from A1, and P2 is
E N N E N E from A2. They meet at (2, 2) and (3, 3); the first point of P1 that lies on P2 is v = (2, 2). The swap
exchanges the parts of the two paths after v, so that the new path from A1 ends at B2 and the new path from A2 ends at
B1. The method: the program builds the paths, finds v, swaps the tails, checks that the first meeting point of the new
P1 is again v and that a second swap gives the old paths back.
"""

from mhb.figlib import FULL, figure, style

STEP = {"E": (1, 0), "N": (0, 1)}


def walk(start, word):
    pts = [start]
    for s in word:
        pts.append((pts[-1][0] + STEP[s][0], pts[-1][1] + STEP[s][1]))
    return pts


P1 = walk((0, 1), "NEENEN")
P2 = walk((1, 0), "ENNENE")
assert P1[-1] == (3, 4) and P2[-1] == (4, 3)


def swap(p, q):
    v = next(x for x in p if x in q)
    i, j = p.index(v), q.index(v)
    return p[:i] + q[j:], q[:j] + p[i:], v


Q1, Q2, V = swap(P1, P2)
assert V == (2, 2) and Q1[-1] == (4, 3) and Q2[-1] == (3, 4)
R1, R2, V2 = swap(Q1, Q2)
assert V2 == V and (R1, R2) == (P1, P2)

ALT = ("Two panels with a square grid. Left: a path from A1 to B1 in the first colour and a path from A2 to B2 in "
       "the second colour; they meet at a point v, which is marked, and again later. Right: the same steps, but after "
       "v each path follows the other one, so the path from A1 now ends at B2 and the path from A2 ends at B1.")


def panel(c, x0, p, q, heads):
    c.grid(x0 - 0.5, x0 + 4.5, -0.5, 4.5, step=1.0, color="light")
    sh = [(x0 + x, y) for x, y in p]
    sq = [(x0 + x, y) for x, y in q]
    c.polyline(sh, color="series1", width=style.CURVE)
    c.polyline(sq, color="series2", width=style.CURVE, dash="dashed")
    c.point(sh[0], "A_1", pos="left", color="series1", r=2.2)
    c.point(sq[0], "A_2", pos="below", color="series2", r=2.2)
    c.point((x0 + 3, 4), "B_1", pos="above", r=2.2)
    c.point((x0 + 4, 3), "B_2", pos="right", r=2.2)
    c.circle((x0 + V[0], V[1]), 0.22, color="ink", width=style.CTRL)
    c.label((x0 + V[0], V[1]), "v", pos="above left", gap=6)


@figure("d2-lgv-tail-swap", size=(FULL, 1.7), alt=ALT)
def tail_swap(c):
    panel(c, 0, P1, P2, None)
    c.arrow((5.0, 2.0), (6.0, 2.0), color="ink", width=style.VECTOR)
    panel(c, 6.5, Q1, Q2, None)
