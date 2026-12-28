"""A15, Chapter 9, fig:liet-witt. The second case of the proof of the extension theorem: u goes to u + p in H, and z to z'."""

from mhb.figlib import WIDE, figure, tint

EX, EY = (1.0, 0.0), (0.42, 0.40)   # the picture of the plane H


def h(a, b, up=0.0):
    return (a * EX[0] + b * EY[0], a * EX[1] + b * EY[1] + up)


O, P, U = h(0, 0), h(2.5, 0), h(0.5, 2.6)
GU = (U[0] + P[0], U[1] + P[1])
Z, Z2 = (0.55, 2.3), (1.75, 2.35)
ALT = ("A gray parallelogram stands for the plane H. In it three arrows start at a common point: p to the right, u, and g(u) = u + p. A dashed line joins the tips "
       "of u and g(u). Two arrows z and z' point upwards out of the plane. A curved arrow leads from z to z'.")


@figure("a15-liet-witt", size=(WIDE * 0.92, 2.2), alt=ALT)
def witt(c):
    c.polygon([h(-1.6, -1.4), h(4.4, -1.4), h(4.4, 4.2), h(-1.6, 4.2)], fill=tint("muted", 0.8), color="muted", width=0.7)
    c.label(h(4.0, -0.95), "H", pos="center", size="small", color="muted")
    c.segment(U, GU, color="accent", width=0.9, dash="dashed")
    c.arrow(O, P, color="ink", width=1.3)
    c.arrow(O, U, color="ink", width=1.3)
    c.arrow(O, GU, color="accent", width=1.6)
    c.arrow(O, Z, color="ink", width=1.3)
    c.arrow(O, Z2, color="accent", width=1.6)
    c.point(O, r=2.0)
    c.label(P, "p", pos="right", size="small")
    c.label(U, "u", pos="above", size="small")
    c.label(GU, "g(u) = u + p", pos="above", size="small", color="accent")
    c.label(Z, "z", pos="left", size="small")
    c.label(Z2, "z' = g(z)", pos="right", size="small", color="accent")
    n = 20
    c.path([(Z[0] + (Z2[0] - Z[0]) * (0.08 + 0.84 * t / n), Z[1] + 0.12 + 0.33 * 4 * (t / n) * (1 - t / n)) for t in range(n + 1)], color="muted", width=0.8, arrow="->")
