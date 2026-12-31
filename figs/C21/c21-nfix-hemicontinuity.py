"""C21, Chapter 3, fig:nfix-hemicontinuity. Two correspondences of [-1, 1] to [0, 1].

F_1(x) = {0} for x != 0 and F_1(0) = [0, 1]; F_2(x) = {0} for x <= 0 and F_2(x) = [0, 1] for x > 0. The program
checks the facts of the text on the sequence x_k = 1/k: the graph of F_1 is closed under these limits, but the point
1 of F_1(0) is not a limit of points y_k in F_1(x_k); the points (x_k, 1) lie in the graph of F_2, but their limit
(0, 1) does not, while 0 lies in every value of F_2.
"""

from fractions import Fraction as F

from mhb.figlib import figure


def f1(x, y):
    return 0 <= y <= 1 and (y == 0 or x == 0)


def f2(x, y):
    return 0 <= y <= 1 and (y == 0 or x > 0)


XS = [F(1, k) for k in range(1, 200)]
assert all(not f1(x, y) for x in XS for y in (F(1), F(1, 2), F(1, 10))) and f1(0, 1)
assert all(f2(x, 1) for x in XS) and not f2(0, 1)
assert all(f2(x, 0) for x in [F(-1), F(-1, 2), F(0)] + XS)

DX = 3.0  # the shift of the right panel
ALT = ("Two panels with x from -1 to 1 and y from 0 to 1. Left: the graph of F_1 in accent is the segment y = 0 and "
       "the vertical segment over x = 0. Right: the graph of F_2 in accent is the segment y = 0 for x <= 0 and the "
       "shaded rectangle over 0 < x <= 1, whose left edge x = 0 is dashed since it is not in the graph, except "
       "the point (0, 0).")


def frame(p, dx, name):
    # the axis of y stands at x = -1.2, so that it does not cover the graphs over x = 0
    p.arrow((dx - 1.2, 0), (dx + 1.3, 0), color="muted", width=0.5)
    p.arrow((dx - 1.2, 0), (dx - 1.2, 1.3), color="muted", width=0.5)
    p.label((dx + 1.3, 0), "x", pos="below", gap=3)
    p.label((dx - 1.2, 1.3), "y", pos="left", gap=3)
    for t in (-1, 0, 1):
        p.segment((dx + t, -0.03), (dx + t, 0.03), color="ink", width=0.5)
        p.label((dx + t, 0), str(t), pos="below", gap=3, size="footnotesize")
    p.segment((dx - 1.23, 1), (dx - 1.17, 1), color="ink", width=0.5)
    p.label((dx - 1.2, 1), "1", pos="left", gap=3, size="footnotesize")
    p.label((dx - 0.6, 0.7), name, gap=0)


@figure("c21-nfix-hemicontinuity", size=(4.6, 1.9), alt=ALT)
def hemicontinuity(p):
    p.view(-1.55, DX + 1.45, -0.35, 1.45)
    frame(p, 0, "F_1")
    p.segment((-1, 0), (1, 0), color="accent", width=1.3)
    p.segment((0, 0), (0, 1), color="accent", width=1.3)
    frame(p, DX, "F_2")
    p.region([(DX, 0), (DX + 1, 0), (DX + 1, 1), (DX, 1)], color="accent")
    p.segment((DX + 1, 0), (DX + 1, 1), color="accent", width=1.3)
    p.segment((DX, 1), (DX + 1, 1), color="accent", width=1.3)
    p.segment((DX, 0), (DX, 1), color="accent", width=1.0, dash="dashed")
    p.segment((DX - 1, 0), (DX + 1, 0), color="accent", width=1.3)
