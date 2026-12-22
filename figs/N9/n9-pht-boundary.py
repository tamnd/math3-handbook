"""N9, Chapter 5, fig:pht-boundary. The space-time cylinder over U = (0, 1) with T = 1 and its parabolic boundary."""

from mhb.figlib import FULL, figure

P, Q = (0.4, 0.45), (0.7, 1.0)
assert 0 < P[0] < 1 and 0 < P[1] < 1 and 0 < Q[0] < 1 and Q[1] == 1

ALT = ("A square with x across and t upward. The bottom and the two sides are thick, and the top is dashed. The point P is "
       "inside the square and the point Q is on the top.")


@figure("n9-pht-boundary", size=(FULL * 0.7 * 0.95, 2.4), aspect="equal", alt=ALT)
def boundary(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="light")
    c.path([(1, 0), (1.45, 0)], color="ink", width=0.5, arrow="->")
    c.path([(0, 1), (0, 1.3)], color="ink", width=0.5, arrow="->")
    c.label((1.45, 0), "x", pos="right", size="footnotesize")
    c.label((0, 1.3), "t", pos="above", size="footnotesize")
    c.path([(0, 1), (1, 1)], color="ink", width=0.8, dash="dashed")
    c.path([(0, 1), (0, 0), (1, 0), (1, 1)], color="series2", width=2.0)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=4)
    c.label((1, 0), "1", pos="below", size="footnotesize", gap=4)
    c.label((0, 1), "1", pos="left", size="footnotesize", gap=4)
    c.label((1, 0.5), r"\Gamma_T", pos="right", size="footnotesize", color="series2", gap=4)
    c.label((0.18, 0.18), "U_T", pos="center", size="footnotesize")
    c.point(P, color="ink")
    c.label(P, "P", pos="left", size="footnotesize", gap=4)
    c.label(P, "u_t = 0", pos="right", size="footnotesize", gap=4)
    c.point(Q, color="ink")
    c.label(Q, "Q", pos="below", size="footnotesize", gap=4)
    c.label(Q, r"u_t \ge 0", pos="above", size="footnotesize", gap=4)
