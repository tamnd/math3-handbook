"""F4, Chapter 7, fig:auto-linarith-certificate. Three half-planes with no common point.

The hypotheses of the first linarith example of Section 7.4: x >= 1, y >= 1 and x + y <= 1. The first two meet in the
quarter-plane [1, oo) x [1, oo), which lies on or above the line x + y = 2 (dashed). The third half-plane lies below
the line x + y = 1. The certificate is the sum of the three inequalities with coefficients 1, 1, 1, which gives
1 <= 0.
"""

from mhb.figlib import FULL, figure, tint

ALT = ("Axes x and y from -1 to 3. The quarter-plane where x is at least 1 and y is at least 1 is shaded in colour. "
       "The line x + y = 1 is drawn, and the half-plane below it is shaded grey. A dashed line x + y = 2 touches the "
       "corner (1, 1) of the quarter-plane. The two shaded parts do not meet. A note says: the sum of 1 - x <= 0, "
       "1 - y <= 0 and x + y - 1 <= 0 is 1 <= 0.")


@figure("f4-auto-linarith-certificate", size=(FULL * 0.8, 2.7), alt=ALT)
def cert(c):
    c.view(-1.2, 5.2, -1.2, 3.4)
    c.axes(-1, 3, -1, 3, xticks=[-1, 1, 2], yticks=[-1, 1, 2], over=0.25)
    c.region([(1, 1), (3, 1), (3, 3), (1, 3)], color="accent", edge="accent")
    c.region([(-1, -1), (2, -1), (-1, 2)], color="muted", edge=None)
    c.segment((-1, 2), (2, -1), color="ink", width=0.7)
    c.segment((-1, 3), (3, -1), color="muted", width=0.5, dash="dashed")
    c.point((1, 1), color="accent")
    c.text((2, 2.2), r"$x \ge 1,\ y \ge 1$", size="footnotesize", color="accent")
    c.text((-0.45, 0.15), r"$x + y \le 1$", size="footnotesize")
    c.text((2.6, -0.55), r"$x + y = 2$", pos="right", size="scriptsize", color="muted")
    c.text((3.45, 1.6), r"$(1 - x) + (1 - y)$", pos="right", size="scriptsize")
    c.text((3.45, 1.25), r"$+\ (x + y - 1)$", pos="right", size="scriptsize")
    c.text((3.45, 0.9), r"$= 1 \le 0$", pos="right", size="scriptsize", color="accent")
