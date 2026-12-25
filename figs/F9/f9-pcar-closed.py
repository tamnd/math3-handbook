"""F9, Chapter 7, fig:pcar-closed. A decreasing sequence, its lower bound, and the sequence below it."""

from mhb.figlib import FULL, figure

P = [(0.4 + 1.25 * k, -0.42 * k) for k in range(4)]      # p_0, ..., p_3
OMEGA = (6.3, -2.2)
NEXT = (7.7, -2.65)
assert all(q[0] > p[0] and q[1] < p[1] for p, q in zip([*P, OMEGA], [*P[1:], OMEGA, NEXT]))

ALT = ("Points p_0, p_1, p_2 and p_3 go down from left to right, joined by lines. Under each step stands the value "
       "that the next condition decides: f(0), f(1) and f(2). Dots follow, and then a larger point p_omega, lower "
       "than all of them. Next to it stands what it decides: the list f(0), f(1), f(2) and so on. One more line "
       "goes from p_omega down to p_(omega+1), and dots follow.")


@figure("f9-pcar-closed", size=(FULL * 0.92, 1.9), alt=ALT)
def closed(c):
    for k, p in enumerate(P):
        if k:
            c.segment(P[k - 1], p, color="accent", width=1.2)
        c.point(p, r=2.0)
        c.label(p, "p_%d" % k, pos="above right", size="footnotesize", gap=4)
        if k:
            x = (P[k - 1][0] + p[0]) / 2
            c.segment((x, (P[k - 1][1] + p[1]) / 2 - 0.1), (x, -2.0), color="muted", width=0.5, dash="dashed")
            c.label((x, -2.0), r"\dot{f}(%d)" % (k - 1), pos="below", size="footnotesize", gap=3)
    for t in (0.3, 0.5, 0.7):
        c.point((P[-1][0] + t * (OMEGA[0] - P[-1][0]), P[-1][1] + t * (OMEGA[1] - P[-1][1])), r=1.0, color="accent")
    c.point(OMEGA, r=2.8, color="accent")
    c.label(OMEGA, r"p_\omega", pos="above right", size="footnotesize", gap=5)
    c.label((OMEGA[0] - 0.1, OMEGA[1]), r"\dot{f}(0), \dot{f}(1), \dot{f}(2), \dots", pos="below left",
            size="footnotesize", gap=6)
    c.segment(OMEGA, NEXT, color="accent", width=1.2)
    c.point(NEXT, r=2.0)
    c.label(NEXT, r"p_{\omega + 1}", pos="above right", size="footnotesize", gap=4)
    for t in (1, 2, 3):
        c.point((NEXT[0] + 0.22 * t, NEXT[1] - 0.07 * t), r=1.0, color="accent")
