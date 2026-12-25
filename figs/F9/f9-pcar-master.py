"""F9, Chapter 7, fig:pcar-master. A countable submodel X, dense sets of X, and a master condition q."""

from mhb.figlib import FULL, figure, tint

BANDS = [(1.75, 2.15), (0.95, 1.35), (0.15, 0.55)]
DOTS = [[0.7, 1.5, 2.3], [0.5, 1.4, 2.2], [0.8, 1.7, 2.5]]
XR = 3.0                                        # the right side of X
P, Q, R = (1.5, 2.6), (4.6, 0.75), (4.9, -0.35)
MEET = [2, 2, 2]                                # the dot of each band that is compatible with r
assert P[0] < XR < Q[0] and Q[1] < P[1] and R[1] < Q[1]
assert all(0 < x < XR for row in DOTS for x in row)

ALT = ("A large frame is the poset P. In its left part a smaller frame is X. Three horizontal bands D_0, D_1 and D_2 "
       "cross the large frame, one below the other, and each has three dots inside X. The point p is in X above the "
       "bands. The point q is outside X, lower than p, and a line joins them. The point r is below q. Dashed lines "
       "go from r to one dot in each band.")


@figure("f9-pcar-master", size=(FULL * 0.9, 2.3), alt=ALT)
def master(c):
    c.rounded_rect(-0.4, -0.8, 6.6, 3.2, 0.25, color="muted", width=0.7)
    c.label((6.6, 3.2), r"\mathbb{P}", pos="right", size="footnotesize", gap=5)
    for k, (u, v) in enumerate(BANDS):
        c.rounded_rect(-0.2, u, 6.4, v, 0.1, color=None, width=0.5, fill=tint("accent", 0.85))
        c.label((6.6, (u + v) / 2), "D_%d" % k, pos="right", size="footnotesize", gap=5)
    c.rounded_rect(0.0, -0.15, XR, 2.95, 0.25, color="ink", width=0.9)
    c.label((0.0, 2.95), "X", pos="below right", size="footnotesize", gap=5)
    for k, row in enumerate(DOTS):
        y = sum(BANDS[k]) / 2
        c.segment(R, (row[MEET[k]], y), color="accent", width=0.8, dash="dashed")
        for x in row:
            c.point((x, y), r=2.0, color="accent")
    c.segment(P, Q, color="ink", width=1.0)
    c.segment(Q, R, color="ink", width=1.0)
    for p, s, pos in ((P, "p", "left"), (Q, "q", "above right"), (R, "r", "right")):
        c.point(p, r=2.3)
        c.label(p, s, pos=pos, size="footnotesize", gap=5)
