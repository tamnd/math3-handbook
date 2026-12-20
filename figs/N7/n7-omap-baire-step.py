"""N7, Chapter 5, fig:omap-baire-step. The first step of the open mapping theorem.

Y is the union of the closed sets n K, with K the closure of T(B_X). By the theorem of Baire one of them, here 2K,
contains a ball B(y_0, r). The set 2K is symmetric, so it contains B(-y_0, r) too. It is convex, so it contains the
midpoints of the two balls, and these fill B(0, r). The picture draws K as an ellipse; the program checks that the
ball about y_0 lies in 2K, and that the midpoint of a point of B(y_0, r) and a point of B(-y_0, r) lies in 2K too.
"""

import math

from mhb.figlib import FULL, figure

A, B = 1.0, 0.6            # the half axes of K
Y0, R = (0.9, 0.35), 0.38   # the ball inside 2K


def in_ellipse(p, s):
    return (p[0] / (s * A)) ** 2 + (p[1] / (s * B)) ** 2 <= 1 + 1e-12


ANG = [2 * math.pi * i / 72 for i in range(72)]
assert all(in_ellipse((Y0[0] + R * math.cos(t), Y0[1] + R * math.sin(t)), 2) for t in ANG)
for t in ANG[::6]:
    for u in ANG[::6]:
        p = (Y0[0] + R * math.cos(t), Y0[1] + R * math.sin(t))
        q = (-Y0[0] + R * math.cos(u), -Y0[1] + R * math.sin(u))
        assert in_ellipse(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), 2)


def ellipse(s):
    return [(s * A * math.cos(t), s * B * math.sin(t)) for t in [2 * math.pi * i / 120 for i in range(120)]]


ALT = ("Two panels. Left: three nested ellipses about the origin, the closures of the images of the balls of radius "
       "1, 2 and 3. A small disc about a point y_0 lies inside the middle ellipse. Right: the middle ellipse with the "
       "disc about y_0 and the mirror disc about -y_0. A dashed segment joins the two centres, and a disc of the same "
       "radius about the origin, the set of the midpoints, lies inside the ellipse.")


@figure("n7-omap-baire-step", size=(FULL, 2.1), panels=2, share=False, aspect="equal", alt=ALT)
def baire_step(left, right):
    left.view(-3.3, 3.3, -2.0, 2.0)
    for s, col in ((1, "series1"), (2, "series2"), (3, "series3")):
        left.polygon(ellipse(s), color=col, width=0.8)
    left.label((0, B), "K", pos="above", size="scriptsize", color="series1", gap=1)
    left.label((0, 2 * B), "2K", pos="above", size="scriptsize", color="series2", gap=1)
    left.label((0, 3 * B), "3K", pos="above", size="scriptsize", color="series3", gap=1)
    left.circle(Y0, R, color="series4", width=0.9)
    left.point(Y0, r=1.3, color="series4")
    left.label(Y0, "y_0", pos="above", size="scriptsize", color="series4", gap=1)
    left.caption = r"$Y = \bigcup_n nK$, and $2K \supseteq B(y_0, r)$"
    right.view(-2.3, 2.3, -1.4, 1.4)
    right.polygon(ellipse(2), color="series2", width=0.8)
    right.circle(Y0, R, color="series4", width=0.9)
    right.circle((-Y0[0], -Y0[1]), R, color="series4", width=0.9)
    right.segment(Y0, (-Y0[0], -Y0[1]), color="muted", width=0.5, dash="dashed")
    right.circle((0, 0), R, color="ink", width=1.0)
    right.point(Y0, r=1.2, color="series4")
    right.point((-Y0[0], -Y0[1]), r=1.2, color="series4")
    right.point((0, 0), r=1.2)
    right.label(Y0, "y_0", pos="right", size="scriptsize", color="series4", gap=2)
    right.label((-Y0[0], -Y0[1]), "-y_0", pos="below", size="scriptsize", color="series4", gap=1)
    right.label((0, -R), "B(0, r)", pos="below", size="scriptsize", gap=1.5)
    right.caption = r"$\tfrac12 \big( B(y_0, r) + B(-y_0, r) \big) \supseteq B(0, r)$"
