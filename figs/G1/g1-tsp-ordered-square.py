"""G1, Chapter 1, fig:tsp-ordered-square. Two basic open sets of the ordered square [0, 1] x [0, 1] in the dictionary
order.

Left: the open interval from p = (0.3, 0.6) to q = (0.7, 0.35), with p before q since 0.3 < 0.7. It holds the points of
the line x = 0.3 above p, all the vertical lines with 0.3 < x < 0.7, and the points of the line x = 0.7 below q. Right:
the open interval from (0.5, 0.3) to (0.5, 0.7), which is the open vertical segment {0.5} x (0.3, 0.7). The program
checks that the dictionary order puts p before q and each sample point drawn in the first set between p and q.
"""

from mhb.figlib import FULL, figure


def before(u, v):
    return u[0] < v[0] or (u[0] == v[0] and u[1] < v[1])


P, Q = (0.3, 0.6), (0.7, 0.35)
S0, S1 = (0.5, 0.3), (0.5, 0.7)
assert before(P, Q) and before(S0, S1)
assert all(before(P, z) and before(z, Q) for z in [(0.3, 0.9), (0.45, 0.0), (0.6, 1.0), (0.7, 0.1)])
SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]

ALT = ("Two unit squares. Left: a shaded band of vertical lines between x = 0.3 and x = 0.7, together with the part of "
       "the line x = 0.3 above a hollow point p and the part of the line x = 0.7 below a hollow point q. Right: a "
       "single short vertical segment in the middle of the square, with hollow end points.")


@figure("g1-tsp-ordered-square", size=(FULL, 1.9), panels=2, alt=ALT)
def ordered_square(a, b):
    for cv in (a, b):
        cv.path(SQUARE, color="muted", width=0.5, closed=True)
        cv.label((0, 0), "0", pos="below left", size="footnotesize")
        cv.label((1, 0), "1", pos="below", size="footnotesize")
        cv.label((0, 1), "1", pos="left", size="footnotesize")
    a.region([(P[0], 0), (Q[0], 0), (Q[0], 1), (P[0], 1)])
    a.segment((P[0], P[1]), (P[0], 1), color="accent", width=1.6)
    a.segment((Q[0], 0), (Q[0], Q[1]), color="accent", width=1.6)
    a.segment((P[0], 0), (P[0], P[1]), color="accent", width=0.5, dash="dashed")
    a.segment((Q[0], Q[1]), (Q[0], 1), color="accent", width=0.5, dash="dashed")
    a.point(P, "p", pos="left", color="accent", hollow=True)
    a.point(Q, "q", pos="right", color="accent", hollow=True)
    a.caption = r"from $p$ to $q$, $p_1<q_1$"
    b.segment(S0, S1, color="accent", width=1.6)
    b.point(S0, color="accent", hollow=True)
    b.point(S1, color="accent", hollow=True)
    b.caption = r"from $(s,t)$ to $(s,u)$"
