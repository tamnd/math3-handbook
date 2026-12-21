"""G1, Chapter 2, fig:tmap-opening. The preimage of an open set under a continuous map is open.

The map is f(x, y) = x^2 + y^2 from the plane to the line, and the open set is V = (1, 2.25). Its preimage is the open
annulus 1 < r < 1.5. Around the point p the disc B of radius delta = 0.2 lies in the annulus, and f(B) is the interval
((r_p - delta)^2, (r_p + delta)^2), which lies in V. The program checks both inclusions on a grid of the disc.
"""

import math

from mhb.figlib import FILL, FULL, figure, tint

A, B = 1.0, 2.25                      # V = (A, B)
P = (0.9, 0.85)
RP = math.hypot(*P)
D = 0.2
assert A < (RP - D) ** 2 and (RP + D) ** 2 < B
for i in range(41):
    for j in range(41):
        x, y = P[0] + D * (i / 20 - 1), P[1] + D * (j / 20 - 1)
        if math.hypot(x - P[0], y - P[1]) < D:
            assert A < x * x + y * y < B          # B lies in the preimage of V
LX = 3.1                              # the line R drawn upright at x = LX, the value t at height t - 1.5


def h(t):
    return t - 1.5


ALT = ("On the left, a shaded open ring in the plane between two dashed circles, labelled as the preimage of V. "
       "A point p in the ring has a small dashed disc B around it, inside the ring. An arrow labelled f goes to an "
       "upright number line on the right, where a shaded interval V holds a darker interval f(B) and the point f(p).")


@figure("g1-tmap-opening", size=(FULL, 2.5), alt=ALT)
def opening(c):
    c.circle((0, 0), math.sqrt(B), color=None, fill=tint("accent", 0.85), layer=FILL)
    c.circle((0, 0), math.sqrt(A), color=None, fill="white", layer=FILL)
    c.circle((0, 0), math.sqrt(B), color="accent", width=0.8, dash="dashed")
    c.circle((0, 0), math.sqrt(A), color="accent", width=0.8, dash="dashed")
    c.circle(P, D, color="ink", width=0.6, dash="dashed", fill=tint("accent", 0.6))
    c.point(P, r=1.4)
    c.label(P, "p", pos="below", size="footnotesize", gap=2, halo=True)
    c.label((P[0] + 0.2, P[1] + 0.12), "B", pos="above right", size="footnotesize")
    c.label((-1.08, -1.08), r"f^{-1}(V)", pos="below left", size="footnotesize", color="accent")
    c.point((0, 0), r=1.0, color="muted")
    # the line R
    c.segment((LX, h(0)), (LX, h(3)), color="ink", width=0.8)
    for t in (0, 1, 2, 3):
        c.tick((LX, h(t)), direction=(1, 0), length=3)
        c.label((LX, h(t)), str(t), pos="left", size="scriptsize", gap=3)
    c.segment((LX, h(A)), (LX, h(B)), color=tint("accent", 0.5), width=4.0)
    c.segment((LX, h((RP - D) ** 2)), (LX, h((RP + D) ** 2)), color="accent", width=4.0)
    c.point((LX, h(A)), r=1.6, hollow=True, color="accent")
    c.point((LX, h(B)), r=1.6, hollow=True, color="accent")
    c.point((LX, h(RP ** 2)), r=1.4)
    c.label((LX + 0.08, h(B)), "V", pos="right", size="footnotesize", color="accent", gap=4)
    c.label((LX + 0.08, h(RP ** 2)), "f(p)", pos="right", size="footnotesize", gap=4)
    c.label((LX - 0.08, h(1.6)), "f(B)", pos="left", size="footnotesize", color="accent", gap=4)
    c.arrow((1.75, 0.2), (2.55, 0.2), width=0.6, label="f", pos="above", at=0.5)
    c.label((LX, h(3)), r"\mathbb{R}", pos="above", size="footnotesize", gap=3)
    c.label((-1.5, 1.5), r"\mathbb{R}^2", pos="right", size="footnotesize", color="muted")
