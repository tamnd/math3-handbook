"""F9, Chapter 5, fig:fnam-mixing. One name that behaves as a different name below each member of an antichain."""

from mhb.figlib import FULL, figure, tint

X = [-2.6, 0.0, 2.6]
HALF, HEIGHT = 1.0, 1.5
assert all(b - a > 2 * HALF for a, b in zip(X, X[1:]))           # the three parts have nothing in common

ALT = ("The condition 1 at the top, with lines down to three conditions q_0, q_1 and q_2. Below each of them is a shaded "
       "triangle, and the three triangles do not meet. In the triangles are the labels pi = nu_q0, pi = nu_q1 and "
       "pi = nu_q2. A coloured path G goes from the top through q_1 down into the middle triangle.")


@figure("f9-fnam-mixing", size=(FULL * 0.82, 2.1), alt=ALT)
def mixing(c):
    top = (0.0, 2.9)
    for k, x in enumerate(X):
        q = (x, 1.75)
        on = k == 1
        c.polygon([q, (x + HALF, q[1] - HEIGHT), (x - HALF, q[1] - HEIGHT)], color="accent" if on else "muted", width=0.6,
                  fill=tint("accent", 0.85) if on else tint("ink", 0.94))
        c.segment(top, q, color="accent" if on else "muted", width=1.6 if on else 0.8)
        c.label((x, -0.1), rf"\pi = \nu_{{q_{k}}}", pos="center", size="footnotesize", color="accent" if on else "ink")
    c.polyline([(0, 1.75), (0.12, 1.4), (-0.08, 1.05), (0.1, 0.7), (0.0, 0.25)], color="accent", width=1.6)
    c.label((0.1, 0.7), "G", pos="right", size="footnotesize", color="accent", gap=4)
    for k, x in enumerate(X):
        c.point((x, 1.75), r=2.4, color="accent" if k == 1 else "ink")
        c.label((x, 1.75), f"q_{k}", pos="right" if k else "left", size="footnotesize", gap=6)
    c.point(top, r=2.4, color="ink")
    c.label(top, r"\mathbb{1}", pos="above", size="footnotesize", gap=4)
